import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {pipeline} from 'node:stream/promises';
import {setTimeout as sleep} from 'node:timers/promises';

async function matches(file, spec) {
  if (fs.statSync(file,{throwIfNoEntry:false})?.size !== spec.size) return false;
  const hash=createHash('sha256');
  for await (const chunk of fs.createReadStream(file)) hash.update(chunk);
  return hash.digest('hex') === spec.sha256;
}

// Keep incomplete transfers across runs. Only promote files after a full validation.
export async function download(url, file, spec, request=fetch) {
  if (await matches(file,spec)) return;
  const part=file+'.part';
  for(let attempt=0;attempt<4;attempt++){
    const controller=new AbortController();
    const timer=setTimeout(()=>controller.abort(),120000);
    try {
      let bytes=fs.statSync(part,{throwIfNoEntry:false})?.size || 0;
      if(bytes===spec.size && await matches(part,spec)){
        fs.renameSync(part,file);
        return;
      }
      if(bytes>=spec.size) bytes=0;
      const response=await request(url,{
        headers:{'Accept-Encoding':'identity',...(bytes?{Range:'bytes='+bytes+'-'}:{})},
        signal:controller.signal
      });
      if(response.status===200) bytes=0;
      else if(response.status!==206 || response.headers.get('content-range')!==
        'bytes '+bytes+'-'+(spec.size-1)+'/'+spec.size) {
        await response.body?.cancel();
        throw Error('Unexpected model response '+response.status);
      }
      let next=bytes+128*1024*1024;
      await pipeline(response.body,async function*(chunks){
        for await(const chunk of chunks){
          timer.refresh();
          bytes+=chunk.length;
          if(bytes>spec.size)throw Error('File exceeds expected size');
          if(bytes>=next){
            console.log('Whisper large-v3 '+Math.floor(bytes*100/spec.size)+'%');
            next=bytes+128*1024*1024;
          }
          yield chunk;
        }
      },fs.createWriteStream(part,{flags:bytes?'a':'w'}));
      if(bytes!==spec.size)throw Error('Incomplete model transfer');
      if(!await matches(part,spec)){
        fs.unlinkSync(part);
        throw Error('Model SHA-256 mismatch');
      }
      fs.renameSync(part,file);
      return;
    } catch(error){
      if(attempt===3 || /mismatch|exceeds/.test(error.message))throw error;
      console.warn('Whisper download interrupted. Retrying...',error.message);
      await sleep(1000*2**attempt);
    } finally {
      clearTimeout(timer);
    }
  }
}
