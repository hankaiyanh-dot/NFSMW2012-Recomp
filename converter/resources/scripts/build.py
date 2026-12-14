import argparse,pathlib,os,platform,shutil,subprocess,sys,plistlib,hashlib
p=argparse.ArgumentParser()
for k in ('iso','sdk','driver','output'):p.add_argument('--'+k,type=pathlib.Path,required=True)
p.add_argument('--jobs',type=int,default=4,choices=range(1,9))
p.add_argument('--language',choices=['en','tc'],default='en')
a=p.parse_args(); P=pathlib.Path(__file__).resolve().parent
iso,sdk,driver,out=(getattr(a,k).expanduser().resolve() for k in ('iso','sdk','driver','output'))
def run(*args,**kw):subprocess.run([str(x) for x in args],check=True,**kw)
def read(*args):return subprocess.check_output([str(x) for x in args],text=True)
if platform.system()!='Darwin' or platform.machine()!='arm64':p.error('Apple Silicon Mac required')
if out.exists():p.error('Output already exists')
if not out.parent.is_dir():p.error('Output parent does not exist')
for tool in ('cmake','ninja','clang++'):
    if not shutil.which(tool):p.error('Missing '+tool)
if not (sdk/'bin/rexglue').is_file():p.error('Invalid SDK')
if '0.14.0' not in read(sdk/'bin/rexglue','--version'):p.error('ReXGlue 0.14.0 required')
if not driver.is_file() or hashlib.sha256(driver.read_bytes()).hexdigest()!='c99920b9d8f04c3c371b3e5cf5a1de131d4dc26c0aee1897f60509b336e9057b':p.error('Requires validated Metal alpha driver')
run('/usr/bin/codesign','--verify',driver)
run(sys.executable,P/'media_check.py',iso)
if shutil.disk_usage(out.parent).free<4*1024**3:p.error('4 GiB free required')
out.mkdir()
run(sys.executable,P/'prepare.py','--iso',iso,'--sdk',sdk,'--output',out/'work','--configure','--jobs',a.jobs)
run('cmake','--build',out/'work/build','--config','Release','-j',a.jobs)
B=out/'work/build/Release'
app=out/'NFSMW2012 Metal.app'; C=app/'Contents'; M=C/'MacOS'; R=C/'Resources'
M.mkdir(parents=True);R.mkdir()
for f in B.iterdir():
    if f.is_file() and (f.name=='mw2012' or f.suffix=='.dylib') and not any(x in f.name.lower() for x in ('vulkan','moltenvk','xenos-metal')):shutil.copy2(f,M/f.name)
shutil.copy2(driver,M/'librexgpu-xenos-metal.dylib')
for f in M.iterdir():
    if read('/usr/bin/lipo','-archs',f).strip()!='arm64':raise RuntimeError('Non ARM64: '+f.name)
    lines=read('/usr/bin/otool','-l',f).splitlines()
    paths=[lines[i+2].strip().split(' (offset ',1)[0][5:] for i,l in enumerate(lines) if l.strip()=='cmd LC_RPATH']
    for r in paths:
        if r.startswith('/'):run('/usr/bin/install_name_tool','-delete_rpath',r,f)
    if f.name=='librexgpu-xenos-metal.dylib' and '@loader_path' not in paths:run('/usr/bin/install_name_tool','-add_rpath','@loader_path',f)
    run('/usr/bin/codesign','--force','--sign','-',f)
    for line in read('/usr/bin/otool','-L',f).splitlines()[1:]:
        dep=line.strip().split(' (compatibility version',1)[0]
        if dep.startswith(('/usr/lib/','/System/Library/')):continue
        if dep.startswith(('@rpath/','@loader_path/','@executable_path/')) and (M/dep.split('/',1)[1]).is_file():continue
        raise RuntimeError('Unresolved dependency: '+dep)
shutil.copy2(P/'play.py',R/'play.py')
shutil.copy2(P/'media_check.py',R/'media_check.py')
shutil.copy2(P/'play.sh',M/'play');(M/'play').chmod(0o755)
shutil.copy2(P/'driving.args',R/'driving.args')
(R/'media-path.txt').write_text(str(iso))
(R/'language.txt').write_text(a.language)
(R/'tc-overlay').mkdir();shutil.copy2(P/'SKUCONFIG.INI',R/'tc-overlay/SKUCONFIG.INI')
with (C/'Info.plist').open('wb') as f:plistlib.dump({'CFBundleExecutable':'play','CFBundleIdentifier':'local.nfsmw2012.metal.alpha','CFBundleName':'NFSMW2012 Metal','CFBundlePackageType':'APPL','CFBundleVersion':'0.1.0','CFBundleShortVersionString':'0.1.0','LSMinimumSystemVersion':'15.0','NSHighResolutionCapable':True},f)
run('/usr/bin/codesign','--force','--sign','-',app)
run('/usr/bin/codesign','--verify','--deep',app)
print('APP_READY='+str(app),flush=True)
