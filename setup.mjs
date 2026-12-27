#!/usr/bin/env node
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import {python} from './python.mjs';

const source = path.dirname(fileURLToPath(import.meta.url));
const skill = path.join(source,'skills','sana-retake');
const base = path.join(os.homedir(),'.sana-retake');
const root = path.join(base,'runtime');
const file = name => path.join(root,name);
const node = (args,opts={})=>execFileSync(process.execPath,args,{cwd:root,stdio:'inherit',...opts});
const options = process.argv.slice(2);
const supported = ['--help','--doctor','--tools-only'];
if(options.some(x=>!supported.includes(x))) throw Error('Supported options: '+supported.join(' '));
if(options.includes('--help')){
  console.log('Sana-retake • Installs managed tools and the skill for Claude Code and Codex. --doctor checks only. --tools-only skips registering the skill.');
  process.exit(0);
}
const runner=path.join(skill,'scripts','run.mjs');
if(options.includes('--doctor')){
  node([runner,'doctor'],{cwd:source});
  process.exit(0);
}
const [major,minor]=process.versions.node.split('.').map(Number);
if(major<22 || (major===22 && minor<20)) throw Error('Use a standard Node.js 22.20+ or 24 LTS installation.');
if(!['darwin','linux','win32'].includes(process.platform) || !['arm64','x64'].includes(process.arch) || (process.arch==='arm64'&&process.platform==='win32')) throw Error('Unsupported full toolchain platform. Use the skill-only installer.');
fs.mkdirSync(root,{recursive:true});
const lock=path.join(base,'setup.lock');
const fd=fs.openSync(lock,'wx');
try {
  console.log('Sana-retake • managed tools in '+root);
  fs.copyFileSync(path.join(source,'toolchain.json'),file('package.json'));
  fs.copyFileSync(path.join(source,'toolchain-lock.json'),file('package-lock.json'));
  const npmArgs=['ci','--ignore-scripts','--include=optional','--prefer-offline','--no-audit','--no-fund'];
  const env={...process.env,DISABLE_TELEMETRY:'1',PLAYWRIGHT_BROWSERS_PATH:file('browsers')};
  if(process.env.npm_execpath && /npm-cli\.js$/.test(process.env.npm_execpath)) node([process.env.npm_execpath,...npmArgs],{env});
  else execFileSync('npm',npmArgs,{cwd:root,stdio:'inherit',env,shell:process.platform==='win32'});
  const req=createRequire(file('package.json'));
  fs.mkdirSync(file('bin'),{recursive:true});
  for(const tool of ['ffmpeg','ffprobe']){
    const binary=req('@'+tool+'-installer/'+tool).path;
    const dst=file('bin/'+path.basename(binary));
    fs.copyFileSync(binary,dst);
    if(process.platform!=='win32') fs.chmodSync(dst,0o755);
    execFileSync(dst,['-version'],{stdio:'ignore'});
  }
  const candidates=[process.env.SANA_CHROME,'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser'];
  if(process.platform==='win32')for(const dir of [env.PROGRAMFILES,env['PROGRAMFILES(X86)'],env.LOCALAPPDATA].filter(Boolean)) candidates.push(path.join(dir,'Google/Chrome/Application/chrome.exe'));
  let browser=candidates.find(p=>p && path.isAbsolute(p) && fs.existsSync(p));
  if(!browser){
    node([file('node_modules/playwright/cli.js'),'install','chromium','--no-shell'],{env});
    process.env.PLAYWRIGHT_BROWSERS_PATH=env.PLAYWRIGHT_BROWSERS_PATH;
    browser=req('playwright').chromium.executablePath();
  }
  if(!fs.existsSync(browser)) throw Error('No Chromium executable');
  fs.writeFileSync(file('browser.json'),JSON.stringify(browser));
  await python(root);
  node([runner,'doctor'],{env});
  if(!options.includes('--tools-only')){
    node([file('node_modules/skills/bin/cli.mjs'),'add',skill,'-g','-a','codex','claude-code','-y'],{env});
  }
  console.log('Sana-retake • ready. Open a new session.');
} finally {
  fs.closeSync(fd);
  fs.unlinkSync(lock);
}
