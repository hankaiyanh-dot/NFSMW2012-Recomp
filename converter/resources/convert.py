"""Portable, local-only conversion entry point used by both GUI and CLI."""
import argparse,hashlib,os,pathlib,platform,shutil,subprocess,sys,tempfile,zipfile
R=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--iso',type=pathlib.Path,required=True)
p.add_argument('--output',type=pathlib.Path,required=True)
p.add_argument('--language',choices=['tc','en'],default='tc')
p.add_argument('--jobs',type=int,choices=range(1,9),default=4)
p.add_argument('--check',action='store_true')
p.add_argument('--driver',type=pathlib.Path,required=True)
p.add_argument('--sdk-zip',type=pathlib.Path,required=True)
p.add_argument('--tool-bin',type=pathlib.Path,help='Optional directory with CMake and Ninja')
a=p.parse_args()
iso=a.iso.expanduser().resolve();out=a.output.expanduser().resolve()
if platform.machine()!='arm64' or platform.system()!='Darwin':p.error('Apple Silicon Mac required')
if int(platform.mac_ver()[0].split('.')[0])<15:p.error('macOS 15 or newer required')
if out.exists() or not out.parent.is_dir():p.error('Choose a new output directory in an existing folder')
if not iso.is_file() or iso.stat().st_size!=8738846720:p.error('Unsupported disc image size; choose your original supported Xbox 360 ISO')
if shutil.disk_usage(out.parent).free<4*1024**3:p.error('At least 4 GiB free required')
env={k:v for k,v in os.environ.items() if k in ('HOME','USER','LOGNAME','LANG','LC_ALL','LC_CTYPE','TMPDIR','__CF_USER_TEXT_ENCODING')}
env['PATH']='/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin'
if a.tool_bin:env['PATH']=str(a.tool_bin.expanduser().resolve())+':'+env['PATH']
env['PYTHONNOUSERSITE']='1'
def run(*args,**kw):
    subprocess.run([str(x) for x in args],env=env,check=True,**kw)
def sha(f):
    with f.open('rb') as s:
        h=hashlib.sha256()
        for b in iter(lambda:s.read(1<<20),b''):h.update(b)
    return h.hexdigest()
sdkzip=a.sdk_zip.expanduser().resolve();driver=a.driver.expanduser().resolve()
for f,h in [(sdkzip,'d4f9a9705f4b14b35c39716d0086d69d5e567f45d9b769e0acbbebf9afa80914'),(driver,'c99920b9d8f04c3c371b3e5cf5a1de131d4dc26c0aee1897f60509b336e9057b')]:
    if not f.is_file() or sha(f)!=h:p.error('Missing or modified dependency: '+f.name)
print('[1/4] Checking your Mac and original disc...',flush=True)
run('/usr/bin/xcrun','--find','clang++')
for tool in ('cmake','ninja'):
    if not shutil.which(tool,path=env['PATH']):p.error('Install '+tool+' (for example, brew install cmake ninja)')
    run(tool,'--version')
run(sys.executable,R/'scripts/media_check.py',iso)
if a.check:
    print('PREFLIGHT_OK',flush=True);sys.exit(0)
out.mkdir()
work=out/'Build Files';work.mkdir()
tmp=work/'tmp';tmp.mkdir()
env['TMPDIR']=str(tmp)+'/'
env['XDG_CACHE_HOME']=str(work/'cache')
env['CLANG_MODULE_CACHE_PATH']=str(work/'clang-cache')
env['NINJA_STATUS']='[%f/%t %e s] '
print('[2/4] Preparing user-supplied SDK...',flush=True)
run('/usr/bin/ditto','-x','-k',sdkzip,work)
sdk=work/'mac-arm64'
print('[3/4] Converting and compiling native ARM64 game...',flush=True)
run(sys.executable,R/'scripts/build.py','--iso',iso,'--sdk',sdk,'--driver',driver,'--output',work/'result','--jobs',a.jobs,'--language',a.language)
built=work/'result/NFSMW2012 Metal.app'
if not built.is_dir():raise RuntimeError('Game bundle missing')
app=out/'NFSMW2012 Metal.app'
built.rename(app)
print('[4/4] Verifying the final game app...',flush=True)
run('/usr/bin/codesign','--verify','--deep',app)
print('CONVERSION_COMPLETE='+str(app),flush=True)
