import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import {execFileSync} from 'node:child_process';

export async function python(root) {
  const win = process.platform === 'win32';
  const wheel = JSON.parse(fs.readFileSync(new URL('./uv.json', import.meta.url)))[process.platform+'-'+process.arch];
  if (!wheel) throw Error('No Python bootstrap for this platform');
  const uv = path.join(root, win ? 'uv.exe':'uv');
  const stamp = path.join(root,'uv.sha256');
  const digest = bytes => createHash('sha256').update(bytes).digest('hex');
  if (!fs.existsSync(uv) || !fs.existsSync(stamp) ||
      fs.readFileSync(stamp,'utf8') !== wheel.sha256+' '+digest(fs.readFileSync(uv))) {
    const {unzipSync} = createRequire(path.join(root,'package.json'))('fflate');
    const response = await fetch(wheel.url,{signal:AbortSignal.timeout(180000)});
    if (!response.ok) throw Error('uv download failed '+response.status);
    const bytes = new Uint8Array(await response.arrayBuffer());
    if (digest(bytes)!==wheel.sha256) throw Error('uv download checksum failed');
    const values = Object.values(unzipSync(bytes,{filter:f=>f.name.endsWith('/scripts/'+path.basename(uv))}));
    if(values.length!==1) throw Error('Invalid uv distribution');
    fs.writeFileSync(uv+'.tmp',values[0],{mode:0o755});
    fs.renameSync(uv+'.tmp',uv);
    fs.writeFileSync(stamp,wheel.sha256+' '+digest(values[0]));
  }
  const env = {...process.env,UV_PYTHON_INSTALL_DIR:path.join(root,'python'),UV_NO_PROGRESS:'1',UV_NO_CONFIG:'1'};
  const run=(...args)=>execFileSync(uv,args,{stdio:'inherit',env,cwd:root});
  const venv=path.join(root,'venv');
  const py=path.join(venv,win?'Scripts/python.exe':'bin/python');
  if(!fs.existsSync(py))run('venv','--python','3.12','--managed-python',venv);
  const install=(exe,...packages)=>run('pip','install','--only-binary',':all:','--python',exe,...packages);
  install(py,'numpy==2.3.5','scipy==1.18.1','opencv-python-headless==5.1.0.95','scenedetect-headless==0.7.4','librosa==1.0.1','soundfile==0.14.0',
          'pillow==13.0.0','opentimelineio==0.18.1','pysubs2==1.9.1','pyyaml==6.0.5');
  execFileSync(py,['-c','import cv2,scenedetect,librosa,soundfile,PIL,opentimelineio,pysubs2,numpy,scipy,yaml'],{stdio:'inherit',env,cwd:root});
  const speech=path.join(root,'speech',win?'Scripts/python.exe':'bin/python');
  if(!fs.existsSync(speech))run('venv','--python','3.12','--managed-python',path.join(root,'speech'));
  install(speech,'faster-whisper==1.2.1');
  execFileSync(speech,['-c','import faster_whisper'],{stdio:'inherit',env,cwd:root});
  await model(root);
  return py;
}

async function model(root) {
  const dest=path.join(root,'models','tiny');
  const spec=JSON.parse(fs.readFileSync(new URL('./model.json',import.meta.url)));
  fs.mkdirSync(dest,{recursive:true});
  for (const [name, hash] of Object.entries(spec.files)) {
    const file=path.join(dest,name);
    const valid=bytes=>hash.length===64 ?
      createHash('sha256').update(bytes).digest('hex')===hash :
      createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')===hash;
    if(fs.existsSync(file)&&valid(fs.readFileSync(file)))continue;
    console.log('Whisper • '+name);
    const r=await fetch(spec.source+name,{signal:AbortSignal.timeout(300000)});
    if(!r.ok)throw Error('Model download failed '+r.status+' for '+name);
    const bytes=new Uint8Array(await r.arrayBuffer());
    if(!valid(bytes))throw Error('Invalid model asset '+name);
    fs.writeFileSync(file+'.part',bytes);
    fs.renameSync(file+'.part',file);
  }
}
