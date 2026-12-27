import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';

const here=path.dirname(fileURLToPath(import.meta.url));
const root=path.join(os.homedir(),'.sana-retake','runtime');
const local=p=>path.join(root,p);
const req=createRequire(local('package.json'));
const file=local(process.platform==='win32'?'venv/Scripts/python.exe':'venv/bin/python');
const speech=local(process.platform==='win32'?'speech/Scripts/python.exe':'speech/bin/python');
const python=fs.existsSync(file)?file:(process.platform==='win32'?'python':'python3');
const browser=fs.existsSync(local('browser.json'))?JSON.parse(fs.readFileSync(local('browser.json'),'utf8')):undefined;
const win=process.platform==='win32';
const portable=path.join(os.homedir(),'.sana-retake','portable-v1');
const git=path.join(portable,'git');
const gitBin=path.join(git,win?'cmd':'bin');
const managed=fs.existsSync(path.join(gitBin,win?'git.exe':'git'));
const env={...process.env};
for(const key of Object.keys(env))if(key.toLowerCase()==='path')delete env[key];
Object.assign(env,{PATH:[local('bin'),path.dirname(process.execPath),...(managed?[gitBin]:[]),local('node_modules/.bin'),process.env.PATH].filter(Boolean).join(path.delimiter),
  NODE_PATH:local('node_modules'),PLAYWRIGHT_BROWSERS_PATH:local('browsers'),PYTHONDONTWRITEBYTECODE:'1'});
if(managed && !win) {
  env.GIT_EXEC_PATH=path.join(git,'libexec/git-core');
  env.GIT_TEMPLATE_DIR=path.join(git,'share/git-core/templates');
}
if(browser)env.HYPERFRAMES_BROWSER_PATH=browser;
const [cmd,...args]=process.argv.slice(2);
function run(command,argv){
  const p=spawnSync(command,argv,{env,stdio:'inherit'});
  if(p.error)console.error(p.error.message);
  process.exitCode=p.status??1;
}
const scripts={lookup:'lookup.py',cut:'cut.py',changes:'changes.py',media:'media.py'};
if(cmd==='media' && args[0]==='speech')run(speech,[path.join(here,'media.py'),...args,...(args.includes('--model')?[]:['--model',local('models/large-v3')])]);
else if(Object.hasOwn(scripts,cmd))run(python,[path.join(here,scripts[cmd]),...args]);
else if(cmd==='doctor'){
  const results={};
  const test=(id,fn)=>{try{fn();results[id]='ok'}catch(e){results[id]=String(e.message).split('\n')[0];process.exitCode=1}};
  const probe=(name,args)=>{
    const r=spawnSync(name,args,{env,encoding:'utf8',timeout:60000});
    if(r.status!==0)throw Error(r.error?.message||r.stderr?.slice(-350)||'failed');
  };
  test('node',()=>probe(process.execPath,['--version']));
  test('git',()=>probe('git',['--version']));
  for(const bin of ['ffmpeg','ffprobe'])test(bin,()=>probe(local('bin/'+bin+(win?'.exe':'')),['-version']));
  test('python',()=>probe(python,['-c','import cv2,numpy,scipy,scenedetect,librosa,soundfile,PIL,opentimelineio,pysubs2,yaml']));
  test('transcription',()=>probe(speech,['-c','import sys; from faster_whisper import WhisperModel; WhisperModel(sys.argv[1],device="cpu",compute_type="int8",local_files_only=True)',local('models/large-v3')]));
  for(const name of ['playwright','@axe-core/playwright','react','react-dom','gsap','@gsap/react','motion','three','@react-three/fiber','@react-three/drei','@react-three/rapier','@react-three/postprocessing','remotion','@remotion/bundler','@remotion/renderer','sharp','katex','lucide-react','esbuild'])test(name,()=>req(name));
  for(const name of ['hyperframes','@remotion/cli','typescript'])test(name,()=>fs.accessSync(local('node_modules/'+name+'/package.json')));
  test('browser',()=>fs.accessSync(browser,fs.constants.X_OK));
  console.log(JSON.stringify({runtime:root,tools:results},null,2));
} else if(cmd==='ui'){
  const url=new URL(args[0]);
  if(!['http:','https:'].includes(url.protocol)||!['127.0.0.1','[::1]','localhost'].includes(url.hostname))throw Error('Use a local preview URL');
  const {chromium}=req('playwright');
  const {AxeBuilder}=req('@axe-core/playwright');
  const b=await chromium.launch({headless:true,executablePath:browser});
  try{
    for(const width of [390,1440]){
      const context=await b.newContext({viewport:{width,height:900}});
      const page=await context.newPage();
      const errors=[];
      page.on('pageerror',e=>errors.push(e.message.slice(0,120)));
      const res=await page.goto(url.href,{waitUntil:'load',timeout:30000});
      await page.evaluate(()=>document.fonts.ready);
      const layout=await page.evaluate(()=>({overflow:Math.max(0,document.documentElement.scrollWidth-innerWidth),
        missingImages:[...document.images].filter(i=>i.complete&&!i.naturalWidth).length}));
      const {violations}=await new AxeBuilder({page}).analyze();
      const serious=violations.filter(v=>['critical','serious'].includes(v.impact));
      const summary={width,http:res?.status(),...layout,errors:errors.slice(0,3),issues:serious.slice(0,6).map(v=>[v.id,v.nodes.length])};
      console.log(JSON.stringify(summary));
      if(!res?.ok() || layout.overflow || layout.missingImages || errors.length || serious.length)process.exitCode=1;
      await context.close();
    }
  }finally{await b.close()}
} else if(cmd==='python')run(python,args);
else if(['ffmpeg','ffprobe'].includes(cmd))run(local('bin/'+cmd+(win?'.exe':'')),args);
else if(['remotion','hyperframes'].includes(cmd)){
  const entry=cmd==='remotion'?'@remotion/cli/remotion-cli.js':'hyperframes/bin/hyperframes.mjs';
  run(process.execPath,[local('node_modules/'+entry),...args]);
} else {
  console.error('Choose doctor, lookup, changes, ui, media, cut, ffprobe, ffmpeg, python, remotion or hyperframes.');
  process.exitCode=2;
}
