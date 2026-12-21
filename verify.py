"""Run from a checkout of .github next to the four component repositories."""
import argparse
import base64
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

root=Path(__file__).resolve().parents[1]
repos=['.github','norma-core','norma-firmware','norma-hardware','norma-studio']
cli=argparse.ArgumentParser()
cli.add_argument('--host',action='store_true',help='Include C99 comparison and native button tests')
cli.add_argument('--usb',action='store_true',help='Run PTY tests with pyserial')
cli.add_argument('--voice',action='store_true',help='Include Apple Silicon ASR, MLX and speech check')
cli.add_argument('--board',action='store_true',help='Build A0 with PlatformIO, never flash')
args=cli.parse_args()

def run(*command,repo='norma-core'):
    subprocess.run(command,cwd=root/repo,check=True)

def core(name):
    run(sys.executable,'-B','prototype/'+name+'.py')

def resolve(link,doc):
    link=unquote(link.split('#')[0])
    prefix='https://github.com/Norma-Desktop-Bot/'
    if link.startswith(prefix):
        rel=link[len(prefix):]
        if re.fullmatch(r'[^/]+/commit/[0-9a-f]{7,40}',rel):
            # A historical commit URL has no corresponding checkout file.
            return root/rel.split('/')[0]
        return root/rel.replace('/blob/main/','/').replace('/tree/main/','/')
    if not link or '://' in link:
        return doc
    return doc.parent/link

for repo in repos:
    folder=root/repo
    for file in ('README.md','TODO.md'):
        if not (folder/file).exists():
            raise FileNotFoundError(folder/file)
    for md in folder.rglob('*.md'):
        if any(part.startswith('.') for part in md.relative_to(folder).parts):
            continue
        for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
            if not resolve(link,md).exists():
                raise ValueError((md.name,link))
studio=root/'norma-studio'
asset=(studio/'assets/norma.glb').read_bytes()
for page in ('preview.html','expression.html'):
    encoded=re.search(r'<script id="data"[^>]*>([^<]+)</script>',(studio/'design'/page).read_text())
    if not encoded or asset!=(root/'norma-hardware/design/norma.glb').read_bytes() or asset!=base64.b64decode(encoded[1]):
        raise ValueError('Rebuild Studio with the current GLB')
print('Local links, repository layout, GLB and offline previews OK',flush=True)

sys.path.insert(0,str(root/'norma-core/prototype'))
from expression import Cue, KEYWORDS, choose, load_profile
fixture=json.loads(subprocess.check_output(['node','design/test_expression.mjs','--fixture'],cwd=studio))
predict=load_profile(fixture['profile'])
cases={(row['keyword'],row['intensity']) for row in fixture['predictions']}
if cases!={(k,i) for k in KEYWORDS[1:] for i in (1,2,3)}:
    raise ValueError('Incomplete expression coverage')
for row in fixture['predictions']:
    cue=Cue(row['keyword'],row['intensity'])
    if predict(cue.keyword,cue.intensity)!=row['style']:
        raise ValueError('Learned parameters disagree between Core and Studio')
    if choose(cue,allow_head=True)['style']!=fixture['presets'][str(cue.intensity)]:
        raise ValueError('Code presets disagree between Core and Studio')
print('Studio export, Core inference and code fallback OK',flush=True)
run(sys.executable,'-B','-m','unittest','discover','-s','prototype','-q')
for test in ('test_motion.mjs','test_chat.cjs','test_panel.cjs'):
    run('node','web/'+test,repo='norma-studio')
if args.host:
    run(sys.executable,'-B','embedded/verify.py',repo='norma-firmware')
if args.usb:
    core('check_usb')
if args.voice:
    core('check_voice')
if args.board:
    run('pio','run','-e','s3',repo='norma-firmware')
print('All requested checks passed')
