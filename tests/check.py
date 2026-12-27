"""Run with python3 tests/check.py [--full] from the repository."""
from pathlib import Path
import sys
import subprocess
import json
import tempfile
import re
import functools
import http.server
import threading
import os

repo=Path(__file__).resolve().parents[1]
skill=repo/'skills/sana-retake'
scripts=skill/'scripts'
runner=scripts/'run.mjs'
def run(*argv,code=0,cwd=None):
    p=subprocess.run([str(a) for a in argv],cwd=cwd,capture_output=True,text=True,timeout=180)
    assert p.returncode==code,(argv,p.returncode,p.stderr[-1000:],p.stdout[-800:])
    return p.stdout
def tool(*args,**kwargs):
    return run('node',runner,*args,**kwargs)

assert list((repo/'skills').rglob('SKILL.md'))==[skill/'SKILL.md']
assert (skill/'SKILL.md').read_text().startswith('---\nname: sana-retake\n')
for p in [*skill.rglob('*.md'),repo/'README.md']:
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
        if not target.startswith('https://'):
            assert (p.parent/target).is_file(),target
sys.path.insert(0,str(scripts))
sys.dont_write_bytecode=True
import lookup
rows=list(lookup.cards())
assert len(rows)==len(set(r[1] for r in rows))==len(set(r[3] for r in rows))==200
assert len(set(r[0] for r in rows))==10
for area,title,tags,body in rows:
    assert len(body)>70 and lookup.lookup(title,area,1)[0][2]==title,title
tests=[
    ('Исправь форму в CRM при ошибке сервера пишет Сохранено не меняй дизайн','Trace false success'),
    ('Көліктің дыбысын сақта','Vehicle sequence'),
    ('подкаст интервью','Interview highlights'),
    ('Мына подкасттан үш рилс жасап бер','Interview highlights'),
    ('серию из трех казахских вайнов только идеи','Short arc'),
    ('3D товара при скролле на React Three Fiber и GSAP','Scroll choreography'),
    ('r3f lighting','Lighting ratios'),('шрифт','Type system'),('design system','Design system'),
    ('token saver','Context economy'),('ponytail','Simplify without losing behavior'),
    ('sound design','Sound perspective'),('comedy timing','Comic pause'),
    ('remotion','React video'),('capcut','CapCut draft'),('blender','Blender scene')]
for q,title in tests:
    hits=lookup.lookup(q)
    assert title in [r[2] for r in hits],(q,hits)
assert not lookup.lookup('zzunknown')
print('PASS one skill, links, 200 techniques, 16 routing examples')
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    def git(*args):
        return run('git','-c','core.hooksPath=/dev/null','-c','commit.gpgsign=false','-c','user.name=Test','-c','user.email=test@example.invalid',*args,cwd=root)
    git('init','-q')
    def scan():
        return json.loads(run(sys.executable,scripts/'changes.py',cwd=root))
    assert not scan()['review']
    p=root/'app file.js'
    p.write_text('// TODO old\n')
    git('add',p.name)
    assert scan()['review'][0][1]==1
    git('commit','-qm','fixture')
    p.write_text('// TODO old\ntry { save() } catch(e) {}\n')
    (root/'new.ts').write_text('test.skip("pending",()=>{})\n')
    assert scan()['review']==[[p.name,2,'empty handler'],['new.ts',1,'skipped test']]
    print('PASS staged, modified and untracked changes')
    if '--full' not in sys.argv:
        sys.exit(0)
    report=json.loads(tool('doctor'))
    assert all(v=='ok' for v in report['tools'].values())
    print('PASS managed tools',len(report['tools']))
    for name,size,color in [('a','320x180','red'),('b','180x320','blue')]:
        cmd=['ffmpeg','-v','error','-f','lavfi','-i',f'color=c={color}:size={size}:rate=30:duration=2']
        if name=='a':
            cmd+=['-f','lavfi','-i','sine=frequency=440:duration=2','-c:a','aac']
        tool(*cmd,'-c:v','libx264',root/(name+'.mp4'))
    plan=root/'plan.json'
    plan.write_text(json.dumps([{'file':n+'.mp4','in':0.2,'out':1.2} for n in 'ab']))
    out=root/'test.mp4'
    tool('cut',plan,out,'--size','360x640')
    before=out.read_bytes()
    tool('cut',plan,out,code=1)
    assert before==out.read_bytes()
    decoded=json.loads(tool('media','decode',out))
    assert decoded['decoded'] and {t['codec_name'] for t in decoded['streams']}=={'h264','aac'}
    assert abs(float(decoded['format']['duration'])-2)<0.05
    cuts=json.loads(tool('media','scenes',out))
    assert cuts['detected']==2 and abs(cuts['first_24_ranges_in_seconds'][1][0]-1)<0.04
    sample=json.loads(tool('media','beats',out))
    assert sample['seconds_sampled']==2 and sample['bpm_estimate'] is None
    import wave, struct
    with wave.open(str(root/'clicks.wav'),'wb') as w:
        w.setparams((1,2,22050,0,'NONE','NONE'))
        w.writeframes((struct.pack('<h',25000)*120+b'\0\0'*10905)*24)
    tempo=json.loads(tool('media','beats',root/'clicks.wav'))
    assert abs(tempo['bpm_estimate']-120)<4,tempo
    tool('media','speech',out,'--language','en','--output',root/'speech.json')
    speech=json.loads((root/'speech.json').read_text())
    assert speech['model']=='large-v3' and 'words' in speech and 'segments' in speech
    print('PASS assembly, overwrite protection, decode, scene timing, beat and speech execution')
    site=root/'site'
    site.mkdir()
    (site/'index.html').write_text('<!doctype html><html lang="en"><title>Check</title><main><h1>Sample</h1></main></html>')
    (site/'bad.html').write_text('<main style="width:1900px"><button></button></main>')
    handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(site))
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),handler) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        url='http://127.0.0.1:'+str(server.server_port)
        try:
            assert len(tool('ui',url).splitlines())==2
            issues=[json.loads(line) for line in tool('ui',url+'/bad.html',code=1).splitlines()]
            assert all(x['overflow']>0 and x['issues'] for x in issues)
        finally:
            server.shutdown()
    print('PASS clean preview and broken preview at two widths')
