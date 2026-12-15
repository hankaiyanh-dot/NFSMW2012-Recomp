"""BSD-3-Clause: read-only Mach-O gate for ReXGlue guest-code stop ranges."""
import struct
from pathlib import Path

def inspect(path):
    b=Path(path).read_bytes()
    if len(b)<32:raise ValueError("truncated Mach-O")
    magic,cpu,_,kind,ncmd,size,_,_=struct.unpack_from("<8I",b)
    if magic!=0xfeedfacf or cpu!=0x0100000c or kind not in (2,6) or 32+size>len(b):
        raise ValueError("expected linked thin ARM64 Mach-O")
    off=32;sections=[];guest=[];symtab=None
    for _ in range(ncmd):
        if off+8>32+size:raise ValueError("truncated load command")
        cmd,sz=struct.unpack_from("<II",b,off)
        if sz<8 or off+sz>32+size:raise ValueError("invalid load command")
        if cmd==0x19:
            if sz<72:raise ValueError("truncated segment")
            initprot,nsect=struct.unpack_from("<II",b,off+60)
            if 72+nsect*80>sz:raise ValueError("invalid section table")
            for j in range(nsect):
                p=off+72+j*80
                sec,seg,addr,length,offset,align,_,_,flags,_,_,_=struct.unpack_from("<16s16sQQ8I",b,p)
                sections.append((seg.rstrip(bytes([0])),sec.rstrip(bytes([0]))))
                if sections[-1]==(b"__TEXT",b"__rexguest"):
                    if not length or offset+length>len(b) or not initprot&4 or not flags&0x80000000:
                        raise ValueError("guest code section absent, empty, or not executable instructions")
                    guest.append((len(sections),addr,length))
        elif cmd==2:
            if sz!=24 or symtab is not None:raise ValueError("invalid symbol table command")
            symtab=struct.unpack_from("<4I",b,off+8)
        off+=sz
    if off!=32+size or len(guest)!=1 or symtab is None:raise ValueError("unique guest section and symbol table required")
    index,addr,length=guest[0]
    symoff,count,stroff,strsize=symtab
    if symoff+count*16>len(b) or stroff+strsize>len(b):raise ValueError("invalid symbol table bounds")
    total=0
    for i in range(count):
        nameoff,typ,sect,_,value=struct.unpack_from("<IBBHQ",b,symoff+i*16)
        if typ&0xe0 or typ&0x0e!=0x0e:continue
        if nameoff>=strsize:raise ValueError("invalid symbol name")
        end=b.find(bytes([0]),stroff+nameoff,stroff+strsize)
        if end<0:raise ValueError("unterminated symbol")
        name=b[stroff+nameoff:end]
        if not name.startswith(b"___imp__sub_"):continue
        total+=1
        if sect!=index or not addr<=value<addr+length:
            raise ValueError("guest function outside stop range: "+name.decode("ascii","replace"))
    if not total:raise ValueError("no identifiable generated guest symbols")
    return {"guest_section_bytes":length,"guest_symbols_checked":total}

if __name__=="__main__":
    import json,sys
    for p in sys.argv[1:]:print(json.dumps({"binary":str(p),**inspect(p)}))
