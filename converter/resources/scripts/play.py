import pathlib,os,subprocess
R=pathlib.Path(__file__).resolve().parent; M=R.parent/'MacOS'
profile=pathlib.Path(os.environ.get('MW_ALPHA_PROFILE',str(pathlib.Path.home()/'Library/Application Support/NFSMW2012 Metal Alpha Portable'))).resolve()
profile.mkdir(parents=True,exist_ok=True)
for n in ('tmp','cache'):(profile/n).mkdir(exist_ok=True)
pathfile=profile/'media-path.txt'
iso=pathlib.Path((pathfile if pathfile.is_file() else R/'media-path.txt').read_text().strip())
if not iso.is_file():
    iso=pathlib.Path(subprocess.check_output(['/usr/bin/osascript','-e','POSIX path of (choose file with prompt "Select supported Xbox 360 ISO")'],text=True).strip())
if not iso.is_file() or iso.stat().st_size!=8738846720:raise SystemExit('Unsupported ISO size')
from media_check import inspect
try: inspect(iso)
except Exception as e:
    subprocess.run(['/usr/bin/osascript','-e','display alert "Unsupported original disc image"'],check=False)
    raise SystemExit(str(e))
pathfile.write_text(str(iso))
opts=[x for x in (R/'driving.args').read_text().splitlines() if x and not x.startswith(('#','--gpu.driver='))]
if (R/'language.txt').read_text().strip()=='tc':opts+=['--kernel.user_language=8','--title.game_vfs_overlay='+str(R/'tc-overlay')]
env=os.environ.copy()
for k in ('MW_TEST_DIR','MW_DEBUG','MW_QA_VPAD','DYLD_LIBRARY_PATH','DYLD_FALLBACK_LIBRARY_PATH','DYLD_INSERT_LIBRARIES'):env.pop(k,None)
env.update(TMPDIR=str(profile/'tmp')+'/',XDG_CACHE_HOME=str(profile/'cache'),REX_METAL_OPTIONS='--log_file=./metal-runtime.log --async_shader_compilation=false --log_level=2 --memexport_await_vertex_exports=true --memexport_await_pixel_exports=true')
os.chdir(profile)
args=[str(M/'mw2012'),'--app.root='+str(profile),'--title.game_root='+str(iso),'--title.entry=DEFAULT.XEX','--gpu.driver=metal','--app.single_instance=MW2012_MetalAlpha_45410961','--log.console=true','--log.file=false',*opts]
os.execve(args[0],args,env)
