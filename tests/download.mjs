import {strict as assert} from 'node:assert';
import {createHash} from 'node:crypto';
import {mkdtempSync,readFileSync,writeFileSync,rmSync,existsSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {download} from '../download.mjs';

const dir=mkdtempSync(join(tmpdir(),'sana download '));
const spec={size:6,sha256:createHash('sha256').update('abcdef').digest('hex')};
try{
  for (const mode of ['new','resume','fresh','cached','complete','corrupt']){
    const file=join(dir,mode);
    const partial=file+'.part';
    if(['resume','fresh'].includes(mode))writeFileSync(partial,'abc');
    if(mode==='cached')writeFileSync(file,'abcdef');
    if(mode==='complete')writeFileSync(partial,'abcdef');
    let calls=0;
    const start=()=>download('fixture',file,spec,async (_,options)=>{
      calls++;
      if(mode==='resume'||mode==='fresh')assert.equal(options.headers.Range,'bytes=3-');
      if(mode==='resume')return new Response('def',{status:206,headers:{'Content-Range':'bytes 3-5/6'}});
      return new Response(mode==='corrupt'?'abcdef'.toUpperCase():'abcdef');
    });
    if(mode==='corrupt'){
      await assert.rejects(start,/SHA-256/);
      assert(!existsSync(file));
    } else {
      await start();
      assert.equal(readFileSync(file,'utf8'),'abcdef');
    }
    assert.equal(calls,['cached','complete'].includes(mode)?0:1);
    assert(!existsSync(partial));
  }
  console.log('PASS new, resume, ignored range, cache, completed part, corrupt transfer');
} finally {
  rmSync(dir,{recursive:true,force:true});
}
