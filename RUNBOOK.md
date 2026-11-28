# QHA World – automatic posting runbook

Each run makes ONE new "QHA Friends" classroom episode (about 50–60 seconds), saves it here,
and schedules it on Instagram (Reel), YouTube (Short) and TikTok through the Metricool connector.

## Fixed settings
- Repo: QHAworld/qhaworld-videos, branch `videos` (never `main`).
- Metricool brand (blogId): `8417279`, timezone `Asia/Riyadh`.
- Networks: instagram + youtube + tiktok in ONE Metricool post (one planner entry).
  If getBrandSettings shows no `tiktokData`, post to instagram + youtube only and mention it in the report.
- YouTube: type `short`, `madeForKids: true` (owner's choice), category `FILM_ANIMATION`,
  privacy `public`, `isAiGeneratedContent: false`.
- Instagram: type `REEL`, `showReelOnFeed: true`, `isAiGenerated: false`.
- TikTok (account qhaworld1): `tiktokData` = `{"title": <episode title>, "privacyOption": "PUBLIC_TO_EVERYONE",
  "disableComment": false, "disableDuet": false, "disableStitch": false, "commercialContentThirdParty": false,
  "commercialContentOwnBrand": false, "autoAddMusic": false, "isAigc": false}`.
- Metricool is on the FREE plan: max 20 published posts per calendar month.
  Before scheduling, count this month's posts with getScheduledPosts
  (from the 1st of the month to the end of the month). If 18 or more already
  exist, do NOT schedule; report that the monthly limit is reached.

## Steps
1. Setup (Python `-I` ignores PYTHON* env vars, so restore stray `.pyc` files before committing):
   ```
   pip install --break-system-packages -q cairosvg piper-tts
   mkdir -p /home/claude/voices && cd /home/claude/voices
   for f in en_US-libritts_r-medium.onnx en_US-libritts_r-medium.onnx.json; do
     [ -s $f ] || curl -sfL -o $f https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/libritts_r/medium/$f
   done
   ```
   The voice file is ~78 MB. If the download fails (huggingface.co / *.hf.co blocked), stop and report it
   (the owner allowed these sites in claude.ai Settings → Capabilities → Allowed websites).
2. Read `state.json` → `k = friends_next`.
3. Episode script: `tools/friends.py` → `FRIENDS[k]`.
   If `k >= len(FRIENDS)`, WRITE ONE NEW EPISODE and append it to `FRIENDS` (see "Writing a new episode").
4. Today = local date in Asia/Riyadh (YYYY-MM-DD). Make the video (takes ~3 minutes):
   `python3 -I tools/make_friends.py k videos/<today>/ep<NNN>-<slug>.mp4`
   (NNN = next number after the last `history` entry, zero-padded to 3; slug from the episode).
5. Check: `ffprobe` duration between 35 and 75 s, and extract 2–3 frames to look at them.
6. Post text: `python3 -I -c "import sys; sys.path.insert(0,'tools'); from friends import friends_episode; import json; print(json.dumps(friends_episode(k)))"`
   Use `yt_title` for the YouTube title and `yt_description` for the post text.
7. Update `state.json`: `friends_next = k + 1`, append to `history`.
8. Commit (video + state.json + friends.py if changed) and push to `videos`:
   `git -c push.negotiate=true push origin videos`.
9. Public link:
   `https://raw.githubusercontent.com/QHAworld/qhaworld-videos/videos/<path>`
   Confirm it returns HTTP 200 (wait ~10 s after the push if needed).
10. Schedule with Metricool `createScheduledPost` for today at the best time:
   call `getBestTimeToPostByNetwork` (instagram, today from now+1h to 22:00) and pick
   the highest value; default 18:00. Do not use a time already taken by another post today.
   The date must be in the future.
11. Report: title, scheduled time, Metricool planner link.

## Writing a new episode
Add a dict to `FRIENDS` in `tools/friends.py`, same shape as the others:
- Topic for toddlers/preschoolers, not used before (check slugs). Mix: ~60% learning, ~25% values /
  good manners (gentle Islamic manners welcome: Bismillah, Alhamdulillah, Salam, sharing). Ideas: shapes in the classroom,
  big and small animals, opposites, fruits and vegetables, sea animals, farm animals, flying things,
  days of the week, healthy habits (wash hands, brush teeth), helping at home, colors of nature.
- 14–18 lines → 50–60 s. Speakers rotate: 'q' Qasim, 'h' Huda, 'a' Aisha, 'all' everyone.
  Kids ask EACH OTHER questions (line ends with '?', wait 1.6) and the next line answers with
  a short chalk `board` text (≤ 16 characters). HOOK: line 1 is an exciting question WITH its prop
  (no greeting first, there is no title card); the answer is line 2; the greeting comes 3rd. End with
  `('all', "Bye bye! See you next time!", None, 0.6, None)`.
- `prop` = a Twemoji code that EXISTS in `tools/icons/` (check with ls), or 'CODExN' for N copies;
  '' to clear the board (shows a recap of all props), None to keep.
- Facts must be correct and gentle. Plain English words (the voice can't read Arabic script;
  "Assalamu alaikum" in Latin letters is fine). No requests to comment/like (made for kids).
- `caption` one or two short sentences with emojis; `tags` 5 hashtags including '#QHAWorld'.
- Render stills first to check: `python3 -I tools/make_friends.py k /tmp/x.mp4 --stills /tmp/st`

## Content / tools
- `tools/make_friends.py` – classroom renderer (voices, lip-sync, gestures, classmates, music).
- `tools/kids.py` – Qasim, Huda, Aisha drawn and shaded; `tools/classroom.py` – room + classmates.
- `tools/make_video.py` + `tools/content.py` – the older ABC/colors format (backup only).
- Icons: Twemoji (CC-BY 4.0) – the credit line is inside every YouTube description.
- Voices: Piper TTS, libritts_r voice model. Fonts: Baloo Bhaijaan 2 (SIL Open Font License).
