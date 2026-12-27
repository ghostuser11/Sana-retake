"""Assemble a small local straight cut from a JSON plan with FFmpeg."""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def run(*argv):
    p = subprocess.run(argv, capture_output=True, timeout=1800)
    if p.returncode:
        raise ValueError(p.stderr.decode(errors='replace')[-600:] or f'{argv[0]} failed')
    return p.stdout


def probe(path):
    return json.loads(run('ffprobe', '-v', 'error', '-protocol_whitelist', 'file',
                          '-show_entries', 'format=duration:stream=codec_type,start_time,duration,width,height,color_transfer:stream_disposition=attached_pic',
                          '-of', 'json', str(path)))


def assemble(plan, out, size):
    if out.suffix.lower() != '.mp4' or out.exists() or out.is_symlink():
        raise ValueError('Choose a new MP4 path')
    if not re.fullmatch(r'[1-9]\d{1,3}x[1-9]\d{1,3}', size):
        raise ValueError('Expected WIDTHxHEIGHT')
    w, h = map(int, size.split('x'))
    if max(w, h) > 4096 or w % 2 or h % 2:
        raise ValueError('Use even dimensions up to 4096')
    shots = json.loads(plan.read_text(encoding='utf-8'))
    if not isinstance(shots, list) or not 1 <= len(shots) <= 32:
        raise ValueError('Expected 1–32 shots')
    args = ['ffmpeg', '-v', 'error', '-xerror', '-nostdin', '-n']
    graph, pairs, cache = [], [], {}
    total = 0
    for i, shot in enumerate(shots):
        if not isinstance(shot, dict) or set(shot) != {'file', 'in', 'out'}:
            raise ValueError(f'Invalid shot {i+1}')
        path = (plan.parent / shot['file']).resolve(strict=True)
        if not path.is_file() or path.suffix.lower() not in {'.mov','.mp4','.mkv','.webm','.m4v'}:
            raise ValueError(f'Unsupported input {i+1}')
        a, b = shot['in'], shot['out']
        if any(type(x) not in (float,int) or not math.isfinite(x) for x in [a,b]) or a < 0 or b-a < 0.1:
            raise ValueError(f'Invalid times for shot {i+1}')
        if path not in cache:
            cache[path] = probe(path)
        info = cache[path]
        video = next((s for s in info['streams'] if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic')), None)
        audio = next((s for s in info['streams'] if s['codec_type']=='audio'), None)
        if not video or video.get('color_transfer') in ('smpte2084','arib-std-b67'):
            raise ValueError(f'Expected SDR video in shot {i+1}')
        if b > float(video.get('duration') or info['format']['duration']) + .001:
            raise ValueError(f'Shot {i+1} exceeds source duration')
        if audio and abs(float(audio.get('start_time',0))-float(video.get('start_time',0))) > .05:
            raise ValueError(f'Track offset in shot {i+1} requires manual sync')
        n = round((b-a)*30)
        t = n/30
        total += n
        args += ['-protocol_whitelist','file','-ss',str(a),'-t',str(t),'-i',str(path)]
        graph.append(f'[{i}:V:0]setpts=PTS-STARTPTS,fps=30,scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p,trim=end_frame={n}[v{i}]')
        src = f'[{i}:a:0]aresample=48000,apad' if audio else 'anullsrc=r=48000:cl=stereo'
        graph.append(f'{src},aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=end_sample={n*1600},asetpts=PTS-STARTPTS[a{i}]')
        pairs.append(f'[v{i}][a{i}]')
    graph.append(''.join(pairs)+f'concat=n={len(shots)}:v=1:a=1[v][a]')
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        result = Path(tmp)/'rough.mp4'
        run(*args, '-filter_complex',';'.join(graph),'-map','[v]','-map','[a]',
            '-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','256k',
            '-movflags','+faststart',str(result))
        streams = probe(result)['streams']
        if {s['codec_type'] for s in streams} != {'video','audio'} or any(abs(float(s['duration'])-total/30)>.05 for s in streams):
            raise ValueError('Unexpected output tracks or duration')
        run('ffmpeg','-v','error','-xerror','-nostdin','-i',str(result),'-map','0','-f','null','-')
        os.link(result,out)
    return dict(output=str(out),seconds=round(total/30,3),shots=len(shots),decoded=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('plan', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--size',default='1920x1080')
    a = p.parse_args()
    try:
        print(json.dumps(assemble(a.plan.absolute(), a.output.absolute(), a.size),ensure_ascii=False))
    except (ValueError, OSError, TypeError, KeyError, OverflowError, subprocess.TimeoutExpired) as exc:
        sys.exit(f'Sana-retake: {exc}')
