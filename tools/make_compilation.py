"""Join several posted vertical videos into one wide (16:9) YouTube video (a long video, not a Short).

Usage: python3 -I tools/make_compilation.py OUT.mp4 TITLE IN1.mp4 IN2.mp4 ...
Each vertical 1080x1920 clip is shown centred at full height on a blurred, darkened copy of itself
(1920x1080, 30 fps), with a short title card at the start. Audio is kept; clips are normalised to 44.1 kHz stereo.
"""
import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'baloo800.ttf')


def esc(s):
    return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", "’").replace('%', '\\%')


def main():
    out, title, clips = sys.argv[1], sys.argv[2], sys.argv[3:]
    if len(clips) < 2:
        raise SystemExit('need at least 2 clips')
    tmp = tempfile.mkdtemp()
    parts = []
    # title card (3 s): blurred first frame + title
    card = os.path.join(tmp, 'card.mp4')
    vf = ('[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,'
          'eq=brightness=-0.25,fps=30,'
          f"drawtext=fontfile={FONT}:text='{esc('QHA World')}':fontcolor=white:fontsize=120:"
          'x=(w-text_w)/2:y=330:shadowcolor=black@0.6:shadowx=4:shadowy=4,'
          f"drawtext=fontfile={FONT}:text='{esc(title)}':fontcolor=0xFFD24A:fontsize=72:"
          'x=(w-text_w)/2:y=520:shadowcolor=black@0.6:shadowx=3:shadowy=3,format=yuv420p[v]')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1', '-i', clips[0], '-f', 'lavfi', '-i',
                    'anullsrc=r=44100:cl=stereo', '-filter_complex', vf, '-map', '[v]', '-map', '1:a',
                    '-frames:v', '90', '-t', '3', '-c:v', 'libx264', '-crf', '21', '-preset', 'veryfast',
                    '-c:a', 'aac', '-ar', '44100', '-ac', '2', card], check=True)
    parts.append(card)
    for i, c in enumerate(clips):
        p = os.path.join(tmp, f'p{i}.mp4')
        fc = ('[0:v]split=2[a][b];'
              '[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:4,eq=brightness=-0.2[bg];'
              '[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,fps=30,setsar=1,format=yuv420p[v];'
              '[0:a]aresample=44100,aformat=channel_layouts=stereo[aud]')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', c, '-filter_complex', fc, '-map', '[v]',
                        '-map', '[aud]', '-c:v', 'libx264', '-crf', '21', '-preset', 'veryfast',
                        '-c:a', 'aac', '-b:a', '160k', p], check=True)
        parts.append(p)
    lst = os.path.join(tmp, 'list.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    '-movflags', '+faststart', out], check=True)
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                       capture_output=True, text=True).stdout.strip()
    print(f'{out} {float(d):.1f}s')


if __name__ == '__main__':
    main()
