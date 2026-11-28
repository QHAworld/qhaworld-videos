# QHA World – automatic posting runbook

Each run makes ONE new learning video, saves it here, and schedules it on
Instagram (Reel) and YouTube (Short) through the Metricool connector.

## Fixed settings
- Repo: QHAworld/qhaworld-videos, branch `videos` (never `main`).
- Metricool brand (blogId): `8417279`, timezone `Asia/Riyadh`.
- Networks: instagram + youtube in ONE Metricool post (one planner entry).
- YouTube: type `short`, `madeForKids: true` (owner's choice), category `FILM_ANIMATION`,
  privacy `public`, `isAiGeneratedContent: false`.
- Instagram: type `REEL`, `showReelOnFeed: true`, `isAiGenerated: false`.
- Metricool is on the FREE plan: max 20 published posts per calendar month.
  Before scheduling, count this month's posts with getScheduledPosts
  (from the 1st of the month to the end of the month). If 18 or more already
  exist, do NOT schedule; report that the monthly limit is reached.

## Steps
1. `pip install --break-system-packages -q cairosvg` (numpy, Pillow and ffmpeg are expected).
2. Read `state.json` → `n = next_episode`.
3. Today = local date in Asia/Riyadh (YYYY-MM-DD). Make the video:
   `python3 -I tools/make_video.py n videos/<today>/ep<NNN>-<slug>.mp4`
   (NNN = n+1 zero-padded to 3; slug = series name + short words, lowercase, dashes).
4. Check the file plays: `ffprobe` duration > 10 s.
5. Get the post text: `python3 -I -c "import sys; sys.path.insert(0,'tools'); from content import episode; import json; print(json.dumps(episode(n)))"`
   Use `yt_title` for the YouTube title and `yt_description` for the post text.
6. Update `state.json`: `next_episode = n + 1`, append to `history`.
7. Commit (video + state.json) and push to `videos`:
   `git -c push.negotiate=true push origin videos`.
8. Public link:
   `https://raw.githubusercontent.com/QHAworld/qhaworld-videos/videos/<path>`
   Confirm it returns HTTP 200 (wait ~10 s after the push if needed).
9. Schedule with Metricool `createScheduledPost` for today at the best time:
   call `getBestTimeToPostByNetwork` (instagram, today from now+1h to 22:00) and pick
   the highest value; default 18:00. The date must be in the future.
10. Report: title, scheduled time, Metricool planner link.

## Content
- `tools/content.py` holds the episode list (colors, ABC, numbers, Arabic letters, shapes).
- `tools/make_video.py` draws the video, composes original music and sound effects.
- Icons: Twemoji (CC-BY 4.0) – the credit line is inside every YouTube description.
- Fonts: Baloo Bhaijaan 2 (SIL Open Font License).
