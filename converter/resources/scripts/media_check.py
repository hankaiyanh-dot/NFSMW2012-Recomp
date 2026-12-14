#!/usr/bin/env python3
"""Local-only media validation and optional extraction; no game content is distributed."""
import argparse, hashlib, json, pathlib, struct, sys
EXPECTED = {
    'DEFAULT.XEX': '81806b65e1ca4a6891cb9c063428f7b205f56715d763897dd8ad082f8649851e',
    'HAWAII.XEX.DLL': '3b6d80ac90422fd6c459cb89550e60bb9de1e5f628d4f494a81c605ba045e1d8',
}
def inspect(path):
    size=path.stat().st_size
    with path.open('rb') as f:
        def read(off,n):
            if off<0 or n<0 or off+n>size: raise ValueError('invalid extent')
            f.seek(off); b=f.read(n)
            if len(b)!=n: raise ValueError('short read')
            return b
        base=next((b for b in (0,0xfb20,0x20600,0x2080000,0xfd90000)
                   if b+65556<=size and read(b+65536,20)==b'MICROSOFT*XBOX*MEDIA'),None)
        if base is None: raise ValueError('GDFX signature not found')
        sec,n=struct.unpack('<II',read(base+65556,8))
        if not 14<=n<=32<<20: raise ValueError('invalid root directory length')
        table=read(base+sec*2048,n)
        seen=set(); todo=[0]; found={}
        while todo:
            i=todo.pop()*4
            if i in seen or i+14>len(table): raise ValueError('invalid directory tree')
            seen.add(i)
            left,right,s,length,attr,k=struct.unpack_from('<HHIIBB',table,i)
            if not k or i+14+k>len(table): raise ValueError('invalid name length')
            name=table[i+14:i+14+k].decode('latin1').upper()
            if left: todo.append(left)
            if right: todo.append(right)
            if name in EXPECTED:
                if name in found or attr&16 or not 4<=length<=64<<20: raise ValueError('invalid module')
                b=read(base+s*2048,length)
                if b[:4]!=b'XEX2': raise ValueError('invalid XEX magic')
                found[name]=b
        if found.keys()!=EXPECTED.keys(): raise ValueError('required root modules missing')
        actual={k:hashlib.sha256(v).hexdigest() for k,v in found.items()}
        if actual!=EXPECTED: raise ValueError('unsupported module SHA-256: '+json.dumps(actual))
        return found,dict(media_size=size,gdfx_offset=base,module_sha256=actual,
                          compatible_module_revision=True,full_disc_integrity_verified=False)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('iso',type=pathlib.Path)
    p.add_argument('--extract',type=pathlib.Path,help='new directory only')
    a=p.parse_args()
    try:
        found,report=inspect(a.iso)
        if a.extract:
            a.extract.mkdir(parents=False,exist_ok=False)
            for k,v in found.items():
                with (a.extract/k).open('xb') as f: f.write(v)
        print(json.dumps(report,indent=2))
    except (OSError,ValueError,struct.error) as e:
        print('Media check failed: '+str(e),file=sys.stderr); return 1
    return 0
if __name__=='__main__': sys.exit(main())
