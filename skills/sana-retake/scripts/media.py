"""Local inspection, scene times, tempo and optional timestamped speech."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def command(*args):
    p = subprocess.run(args,capture_output=True,timeout=1800)
    if p.returncode:
        raise ValueError(p.stderr.decode(errors='replace')[-360:] or 'decode failed')
    return p.stdout


def inspect(path, mode, model=None, language=None):
    path=Path(path).resolve(strict=True)
    if not path.is_file() or path.suffix.lower() not in {'.mp4','.mov','.mkv','.webm','.m4v','.mp3','.wav','.aac','.flac','.ogg','.m4a'}:
        raise ValueError('Expected a local media file')
    src=str(path)
    info=json.loads(command('ffprobe','-v','error','-protocol_whitelist','file','-of','json',
         '-show_entries','format=duration:stream=index,codec_name,codec_type,width,height,avg_frame_rate,sample_rate,start_time,duration',src))
    if mode=='inspect':
        return info
    if mode=='decode':
        command('ffmpeg','-nostdin','-v','error','-xerror','-protocol_whitelist','file',
                '-i',src,'-map','0:v?','-map','0:a?','-f','null','-')
        return {**info,'decoded':True}
    if mode=='scenes':
        from scenedetect import detect,ContentDetector
        times=detect(src,ContentDetector())
        return dict(detected=len(times),first_24_ranges_in_seconds=[[round(a.seconds,3),round(b.seconds,3)] for a,b in times[:24]])
    if not any(s.get('codec_type')=='audio' for s in info['streams']):
        raise ValueError('No audio stream')
    if mode=='beats':
        import numpy as np
        import librosa
        audio=next(s for s in info['streams'] if s['codec_type']=='audio')
        seconds=min(120,float(audio.get('duration',info['format'].get('duration',120))))
        raw=command('ffmpeg','-nostdin','-v','error','-protocol_whitelist','file','-i',src,'-t',str(seconds),'-vn','-ac','1','-ar','22050','-f','f32le','-')
        y=np.frombuffer(raw,dtype='<f4')
        bpm,frames=librosa.beat.beat_track(y=y,sr=22050)
        return dict(seconds_sampled=round(len(y)/22050,3),bpm_estimate=float(np.asarray(bpm).item()) if len(frames)>=4 else None,
                    first_32_beats=librosa.frames_to_time(frames[:32],sr=22050).round(3).tolist())
    if not model or not Path(model).is_dir():
        raise ValueError('Supply a local faster-whisper model directory with --model')
    from faster_whisper import WhisperModel
    engine=WhisperModel(str(Path(model).resolve()),device='cpu',compute_type='int8',local_files_only=True)
    import numpy as np
    import tempfile
    with tempfile.TemporaryDirectory() as directory:
        raw=Path(directory)/'mono.f32'
        command('ffmpeg','-nostdin','-v','error','-protocol_whitelist','file','-i',src,
                '-vn','-ac','1','-ar','16000','-f','f32le',str(raw))
        audio=np.memmap(raw,dtype='<f4',mode='r')
        segments,meta=engine.transcribe(audio,language=language,vad_filter=True,
            beam_size=5,word_timestamps=True,hallucination_silence_threshold=2.0)
        rows,words=[],[]
        for s in segments:
            rows.append([round(s.start,3),round(s.end,3),s.text.strip()])
            words.extend([round(w.start,3),round(w.end,3),w.word,round(w.probability,3)] for w in s.words or [])
        del segments,audio
    return dict(language=meta.language,segments=rows,words=words,model=Path(model).name)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['inspect','decode','scenes','beats','speech'])
    parser.add_argument('file')
    parser.add_argument('--model')
    parser.add_argument('--language')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    try:
        if args.mode=='speech' and args.output is None:
            raise ValueError('Choose a new transcript path with --output')
        data=inspect(args.file,args.mode,args.model,args.language)
        if args.output:
            with args.output.open('x',encoding='utf8') as f:
                json.dump(data,f,ensure_ascii=False)
            print(args.output)
        else:
            print(json.dumps(data,ensure_ascii=False))
    except (ValueError,OSError,ImportError,RuntimeError,subprocess.SubprocessError) as error:
        sys.exit(str(error))
