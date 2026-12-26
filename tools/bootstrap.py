#!/usr/bin/env python3
"""Restore pinned public source dependencies; never fetch game files.

Kinoko, Citro3D and CFL ship patched in vendor/. noclip (with
patches/noclip-brres.patch) and gclib are cloned at their pinned revisions.
cfl-tool's repository is gone (#141); the Mii icon body it gave is committed
(include/mkw/native_mii_icon_body.hpp), so it is no longer fetched.

Git never asks for a GitHub login here: a repository that can't be fetched
stops with a message saying which one."""
import hashlib,json,os,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1];deps=json.loads((root/'dependencies.json').read_text())
PATCHES={'noclip':'patches/noclip-brres.patch'}
def patch_sha(path):
 return hashlib.sha256((root/path).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
# A missing or private repository makes git ask for a username and password,
# which can never work for a public download (#141): fail instead.
ENV=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never',GIT_ASKPASS='')
def git(dest,*args):
 subprocess.run(['git','-C',str(dest),*args],check=True,env=ENV)
def fetch_failed(name,url):
 raise SystemExit(f'Could not download {name} from {url}. Check your internet connection and run the builder '
                  'again. If it keeps failing, that repository may have moved: please report it on the '
                  'project\'s GitHub issues page. Do not type a GitHub username or password for this.')
def apply_patch(name,dest):
 # Which patch this checkout carries is recorded inside its git directory.
 git(dest,'apply',str(root/PATCHES[name]))
 (dest/'.git'/'mkw-patch.sha').write_text(patch_sha(PATCHES[name])+'\n')
for name,folder in (('noclip','noclip'),('gclib','gclib')):
 dest=root/'vendor'/folder;entry=deps[name]
 if dest.exists() and not (dest/'.git').exists():
  raise SystemExit(f'vendor/{folder} is not a git checkout: delete the vendor/{folder} folder and run the builder again')
 if dest.exists():
  actual=subprocess.run(['git','-C',str(dest),'rev-parse','HEAD'],capture_output=True,text=True,env=ENV).stdout.strip()
  if actual!=entry['commit']:
   # A builder folder reused from another version (#144): this third-party
   # checkout moves to this version's revision; nothing of the player's is there.
   print(f'{folder}: moving to this builder\'s revision')
   if subprocess.run(['git','-C',str(dest),'cat-file','-e',entry['commit']+'^{commit}'],capture_output=True,env=ENV).returncode:
    if subprocess.run(['git','-C',str(dest),'fetch','--quiet',entry['url'],entry['commit']],env=ENV).returncode and \
       subprocess.run(['git','-C',str(dest),'fetch','--quiet',entry['url']],env=ENV).returncode:fetch_failed(folder,entry['url'])
   git(dest,'checkout','--force','--detach',entry['commit']);git(dest,'clean','-fdq')
   if name in PATCHES:apply_patch(name,dest)
   continue
  if name in PATCHES:
   # A builder folder reused across versions: when the patch changed, return the
   # pinned checkout to its clean state and apply the current patch (it is
   # third-party source; nothing of the player's lives there).
   marker=dest/'.git'/'mkw-patch.sha'
   if not marker.is_file() or marker.read_text().strip()!=patch_sha(PATCHES[name]):
    print(f'{folder}: updating to this builder\'s patch')
    git(dest,'checkout','--force','--detach',entry['commit']);git(dest,'clean','-fdq')
    apply_patch(name,dest)
  continue
 if subprocess.run(['git','clone','--no-checkout',entry['url'],str(dest)],env=ENV).returncode:fetch_failed(folder,entry['url'])
 git(dest,'checkout','--detach',entry['commit'])
 if name in PATCHES:apply_patch(name,dest)
print('Source dependencies ready. Run npm ci and install requirements.txt into a project virtualenv.')
