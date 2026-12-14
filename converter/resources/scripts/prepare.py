#!/usr/bin/env python3
"""Isolated local source-generation/configure prototype. No public binary packaging."""
import argparse,pathlib,platform,shutil,subprocess,sys,os
P=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--iso',required=True,type=pathlib.Path)
p.add_argument('--sdk',required=True,type=pathlib.Path)
p.add_argument('--output',required=True,type=pathlib.Path)
p.add_argument('--configure',action='store_true')
p.add_argument('--tool-bin',type=pathlib.Path,help='optional directory containing CMake and Ninja')
p.add_argument('--jobs',type=int,default=4,choices=range(1,9))
a=p.parse_args()
sdk=a.sdk.resolve(); out=a.output.resolve(); iso=a.iso.resolve()
if platform.system()!='Darwin' or platform.machine()!='arm64': p.error('Apple Silicon macOS required')
if out.exists(): p.error('output must not exist')
if not (sdk/'bin/rexglue').is_file(): p.error('invalid SDK')
def run(args,**kw): subprocess.run([str(x) for x in args],check=True,**kw)
version=subprocess.check_output([str(sdk/'bin/rexglue'),'--version'],text=True)
if '0.14.0' not in version: p.error('ReXGlue 0.14.0 required')
if a.tool_bin:
    os.environ['PATH']=str(a.tool_bin.resolve())+os.pathsep+os.environ.get('PATH','')
if a.configure and not all(shutil.which(x) for x in ('cmake','ninja')):
    p.error('CMake and Ninja must be on PATH or supplied using --tool-bin')
out.mkdir()
(out/'media').mkdir()
run([sys.executable,P/'media_check.py',iso,'--extract',out/'media/modules'])
shutil.copytree(P/'template/game',out/'game')
(out/'tools').mkdir()
shutil.copy2(P/'check_register.py',out/'tools/check_register.py')
run([sdk/'bin/rexglue','codegen',out/'game/mw2012_manifest.toml','--threads',a.jobs],cwd=out)
run([sys.executable,out/'tools/check_register.py'])
if a.configure:
    run(['cmake','--preset','mac-arm64','-B',out/'build','-DCMAKE_PREFIX_PATH='+str(sdk),
         '-DREXGLUE_RECOMP_OPTIMIZATION=O1','-DREXGLUE_RECOMP_DEBUG_INFO=line-tables-only',
         '-DMW_QA=OFF'],cwd=out/'game')
print('Local source generation complete; no game binary built or distributed.')
