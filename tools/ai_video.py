"""Generate realistic AI videos with fal.ai (runs inside GitHub Actions).

Job file ai-jobs/<slug>.json:
{
  "slug": "baby-animals-1",
  "title": "...",
  "model": "fal-ai/kling-video/v3/standard/text-to-video",   (optional)
  "aspect_ratio": "9:16",                                     (optional)
  "generate_audio": true,                                     (optional)
  "shots": [{"prompt": "...", "duration": "5"}, ...],         each 3-15 s
  "out": "videos/2026-11-29/ai-baby-animals-1.mp4"
}
Result: the video at "out" + ai-jobs/<slug>.status.json  {"ok": true/false, "file"/"error", ...}
Jobs that already have a status file are skipped.
"""
import glob, json, os, subprocess, sys, tempfile, time, traceback
import requests
import fal_client

DEFAULT_MODEL = 'fal-ai/kling-video/v3/standard/text-to-video'


def run_job(job, tmp):
    model = job.get('model', DEFAULT_MODEL)
    parts = []
    for i, shot in enumerate(job['shots']):
        args = {'prompt': shot['prompt'], 'duration': str(shot.get('duration', '5')),
                'aspect_ratio': job.get('aspect_ratio', '9:16')}
        if 'turbo' not in model:
            args['generate_audio'] = bool(job.get('generate_audio', True))
            if job.get('negative_prompt'):
                args['negative_prompt'] = job['negative_prompt']
        print(f'shot {i + 1}/{len(job["shots"])}: {model}', flush=True)
        res = fal_client.subscribe(model, arguments=args, with_logs=False)
        url = res['video']['url']
        raw = os.path.join(tmp, f'raw{i}.mp4')
        with open(raw, 'wb') as f:
            f.write(requests.get(url, timeout=300).content)
        norm = os.path.join(tmp, f'n{i}.mp4')
        has_audio = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index',
                                    '-of', 'csv=p=0', raw], capture_output=True, text=True).stdout.strip() != ''
        vf = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1'
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', raw]
        if has_audio:
            cmd += ['-vf', vf, '-map', '0:v', '-map', '0:a']
        else:
            cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-vf', vf, '-map', '0:v', '-map', '1:a', '-shortest']
        cmd += ['-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-ar', '44100', '-ac', '2', norm]
        subprocess.run(cmd, check=True)
        parts.append(norm)
    lst = os.path.join(tmp, 'list.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    out = job['out']
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
                    '-c', 'copy', '-movflags', '+faststart', out], check=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                               capture_output=True, text=True).stdout.strip() or 0)
    return {'ok': True, 'file': out, 'duration': round(dur, 2), 'model': model}


def main():
    if not os.environ.get('FAL_KEY'):
        print('FAL_KEY secret missing'); sys.exit(1)
    for path in sorted(glob.glob('ai-jobs/*.json')):
        if path.endswith('.status.json'):
            continue
        status_path = path[:-5] + '.status.json'
        if os.path.exists(status_path):
            continue
        job = json.load(open(path))
        t0 = time.time()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                st = run_job(job, tmp)
        except Exception as e:  # report instead of crashing, so the result is visible in the repo
            st = {'ok': False, 'error': f'{type(e).__name__}: {e}'[:2000], 'trace': traceback.format_exc()[-3000:]}
        st['seconds'] = round(time.time() - t0)
        json.dump(st, open(status_path, 'w'), indent=2)
        print(json.dumps(st)[:500], flush=True)


if __name__ == '__main__':
    main()
