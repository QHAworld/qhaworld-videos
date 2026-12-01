# QHA World – automatic posting runbook

Each run makes ONE new "QHA Friends" classroom episode (about 50–60 seconds), saves it here,
and schedules it on Instagram (Reel) and TikTok through the BUFFER connector, and on YouTube (Short)
through the MAKE connector (owner request 2026-11-30; see "YouTube via Make").
Metricool is kept for analytics/best-time data and as a BACKUP poster only. Each video is posted
ONCE per platform – never through both Buffer and Metricool (that would make duplicates).

## Fixed settings
- Repo: QHAworld/qhaworld-videos, branch `videos` (never `main`).
### Buffer (main poster)
- Organization "My organization": `6b0b061041bf8785cd4a4f9a`, timezone `Asia/Riyadh`. Free plan:
  3 channels, max 10 posts waiting in the queue per channel (no monthly cap).
- Channels (one `create_post` call each, same video URL, same `dueAt`):
  - Instagram `qhaworld`: channelId `6b0b06968541f09ecbd59021`,
    metadata `{"instagram": {"type": "reel", "shouldShareToFeed": true, "isAiGenerated": false}}`.
  - YouTube `QHA World`: channelId `6b0b070f8541f09ecbd593ca`,
    metadata `{"youtube": {"type": "short", "title": <yt_title>, "categoryId": "1", "madeForKids": true,
    "privacy": "public", "isAiGenerated": false}}` (category 1 = Film & Animation).
  - TikTok `qhaworld1`: channelId `6b0b06dc8541f09ecbd59235`,
    metadata `{"tiktok": {"title": <episode title>, "isAiGenerated": false}}`.
- All calls: `schedulingType: "automatic"`, `mode: "customScheduled"`, `dueAt` with `+03:00`,
  `assets: [{"video": {"url": <raw.githubusercontent.com link>}}]`, `text` = yt_description.
- If the channel IDs fail, call `get_account` + `list_channels` to find the current ones.

### Metricool (analytics + backup only)
- Brand (blogId): `8417279`, timezone `Asia/Riyadh`. FREE plan: max 20 published posts per month.
- Use it ONLY for a network whose Buffer post failed (or if the Buffer connector is missing).
  Then post just those networks in ONE Metricool post, after checking this month's count with
  getScheduledPosts (1st to end of month): if 18 or more, do not schedule; report it.
- Metricool settings when used: YouTube type `short`, `madeForKids: true`, category `FILM_ANIMATION`,
  privacy `public`, `isAiGeneratedContent: false`; Instagram type `REEL`, `showReelOnFeed: true`,
  `isAiGenerated: false`; TikTok `tiktokData` = `{"title": <episode title>, "privacyOption": "PUBLIC_TO_EVERYONE",
  "disableComment": false, "disableDuet": false, "disableStitch": false, "commercialContentThirdParty": false,
  "commercialContentOwnBrand": false, "autoAddMusic": false, "isAigc": false}`.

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
10. Pick the time: Metricool `getBestTimeToPostByNetwork` (instagram, today from now+1h to 22:00),
   highest value; default 18:00. Must be in the future and not clash with another post today
   (check Buffer `list_posts` status scheduled).
11. Schedule with Buffer `create_post` on Instagram and TikTok (see Fixed settings), and YouTube through
   Make (see "YouTube via Make"). If one fails, do not loop: retry it once, then post only the failed
   network(s) through the backup (YouTube: Buffer; Instagram/TikTok: Metricool, backup rules).
12. Report: title, scheduled time, and for each platform whether it went via Buffer, Make or Metricool.

## 3D story days (owner request, 2026-11-30) – Buffer run only
Every 3rd video is a "QHA Stories" 3D story instead of a QHA Friends classroom episode: in the Buffer run,
if neither of the last two `history` entries has an `episode` starting with `story-`, make a story.
(The Metricool run always makes a QHA Friends episode.)
1. Setup (extra to step 1, ~3 GB, a few minutes):
   `pip install --break-system-packages -q torch diffusers transformers accelerate safetensors "rembg[cpu]" opencv-python-headless`
   Models download from huggingface.co and github.com. If a download is blocked, make a QHA Friends episode instead and say so.
2. `k = stories_next` (state.json). Story: `tools/stories3d.py` → `STORIES[k]`. If `k >= len(STORIES)`, WRITE ONE NEW
   story with the same shape (2 places, 0–1 prop, 6 scenes, 13–15 short lines, gentle problem → kind solution → happy
   ending, a `moral` ≤ 22 characters, caption + 5 tags incl. #QHAWorld). Same content rules as "Writing a new episode";
   no scary or sad-for-long moments. The fixed cast (tools/cast3d/q.png, h.png, a.png) is always all three kids.
3. Pictures (free SD-Turbo on CPU, ~25 s each; run again if it stops for time):
   `U2NET_HOME=/home/claude/u2net python3 -I tools/gen_images.py k /tmp/pics_k 2`
   Make a contact sheet, LOOK at it, and write `/tmp/pics_k/picks.json` (e.g. {"bg0":1,"bg1":0,"prop_x":0}) choosing
   pictures with no people, no doubled objects, no text. If both candidates are bad, delete them and run again with 3.
4. Video (~2 min): `python3 -I tools/make_story3d.py k /tmp/pics_k videos/<today>/ep<NNN>-<slug>.mp4`; check duration
   35–75 s and look at 6 frames (kids visible, captions readable, prop sensible).
5. Post text: `story_episode(k)` from tools/stories3d.py (`yt_title`, `yt_description`).
6. state.json: `stories_next = k + 1`, history entry with `"episode": "story-<k>"`. Commit video + state.json (+ stories3d.py
   if changed), push, public link as in steps 8–9.
7. Post like steps 10–11 but with `isAiGenerated: true` on Instagram, YouTube and TikTok (the pictures are AI-made).

## YouTube via Make (both runs, owner request 2026-11-30)
- Make: organization `9779363` (Free plan: 5 MB file limit, 1000 operations/month, 2 operations per upload),
  team `3817042`, scenario **8897443** "QHA World – YouTube upload" (on-demand, active), YouTube connection
  `13526779` "QHA". Flow: HTTP Download a file → YouTube Upload a Video (private + publishAt = goes public at that
  time, made for kids, category 1 Film & Animation).
- Make a size-capped copy (720x1280, < 5 MB) next to the video and commit/push it with the video:
  `tools/yt_copy.sh videos/<today>/ep<NNN>-<slug>.mp4 videos/<today>/ep<NNN>-<slug>-yt.mp4`
  Check its raw.githubusercontent.com link returns 200.
- Run it: Make `scenarios_run` scenarioId 8897443, `responsive: true`, data
  `{"video_url": <-yt.mp4 raw link>, "title": <yt_title>, "description": <yt_description>,
  "publish_at": "<today>T<HH:MM>:00+03:00" (same time as Buffer), "ai": <true for 3D stories/AI pictures, else false>}`.
  Success = status 1. On failure, read `executions_get-detail`, run once more; if it fails again, schedule the
  YouTube post through Buffer instead (settings above) and say why in the report.
- Never post the same video to YouTube through both Make and Buffer.

## YouTube daily limit in Buffer (only matters when Buffer is the YouTube backup)
Buffer allows at most 2 YouTube posts per day. Before creating the YouTube post, count today's YouTube posts in
`list_posts` (scheduled + sent). If 2 already, schedule the YouTube post for the next day at 12:00 Asia/Riyadh and
say so in the report (Instagram and TikTok keep today's time).

## Two kinds of run (both make a NEW episode – never the same video twice)
- **Buffer run** (task "QHA World video every 2 hours (Buffer)", every 2 hours, owner request 2026-12-01:
  "every 2 hours upload one video"): steps 1–12 above, but post RIGHT AWAY instead of at an evening time:
  Buffer `mode: "shareNow"` on Instagram and TikTok, and Make for YouTube with `publish_at` = now + 15 minutes
  (rounded to the minute, +03:00). Skip step 10 (best time). Every 3rd video is a 3D story (see "3D story days").
  **YouTube: at most 3 videos a day (owner request 2026-12-01; Instagram and TikTok get every video).**
  Post YouTube in this run ONLY if (a) the run starts between 12:00 and 22:59 Asia/Riyadh, and (b) fewer than 3
  `history` entries dated today have a `youtube` value other than `"skipped"` (this includes the Metricool morning
  run). YouTube tool: Make if its tools are available (run it twice at most); otherwise Buffer, but only while
  Buffer has fewer than 2 YouTube posts today. If none of these is possible, skip YouTube for this video – never
  queue it for a later day. Record in the history entry `"youtube": "make" | "buffer" | "metricool" | "skipped"`.
  Keep each run under ~30 minutes; if the 3D-story picture step cannot finish, make a QHA Friends episode instead.
- **Metricool run** (task "QHA World extra video (Metricool)", 20 days a month at 08:41): same steps 1–9,
  then post ONE Metricool `createScheduledPost` with instagram + tiktok (settings under "Metricool"),
  at 10:00 Asia/Riyadh (Metricool's best hour; any free time 10:00–13:00 if 10:00 is taken), and post YouTube
  through Make exactly as in "YouTube via Make" (make the -yt.mp4 copy, `publish_at` = the same time as the
  Metricool post; owner request 2026-11-30). If the Make tools are missing or the Make run fails twice,
  add youtube to that same Metricool post instead (settings under "Metricool") and say so.
  Monthly limit: count this month's Metricool posts with getScheduledPosts (1st to end of month); if 20 or
  more already exist, do NOT make or post a video – report that this month's Metricool allowance is used up.
  Do not use Buffer in this run. Never post YouTube through both Make and Metricool.
- Both runs share `state.json`, so always `git pull` before reading it and push right after updating it.
- Both runs add `"youtube": "make" | "buffer" | "metricool" | "skipped"` to their history entry, so the 3-a-day
  YouTube limit can be counted. The Metricool run always posts YouTube (it is one of the 3).

## Writing a new episode
Add a dict to `FRIENDS` in `tools/friends.py`, same shape as the others:
- Topic for toddlers/preschoolers, not used before (check slugs). Mix: ~60% learning, ~25% values /
  good manners (gentle Islamic manners welcome: Bismillah, Alhamdulillah, Salam, sharing). Ideas: shapes in the classroom,
  big and small animals, opposites, fruits and vegetables, sea animals, farm animals, flying things,
  days of the week, healthy habits (wash hands, brush teeth), helping at home, colors of nature.
- STORY episodes (owner request, 2026-11-30): about every 3rd new episode is a short, gentle
  feelings story with a small problem and a happy ending (examples: `friends-saying-sorry`,
  `friends-helping-a-friend`). Ideas: waiting your turn, a lost toy found, welcoming a new
  classmate, being brave on the first day, helping clean up, telling the truth, cheering up a sad
  friend. Keep it toddler-safe: no scary or dramatic moments, no one hurt badly, sadness only
  briefly, and always end happy with the lesson on the board. Props like 1f622 (sad), 1f60a (happy),
  1f91d (help), 1f917 (hug), 2764 (heart), 1fa79 (bandage), 1f9f1 (blocks) exist in `tools/icons/`.
  New Twemoji icons can be added from
  `https://raw.githubusercontent.com/jdecked/twemoji/main/assets/svg/<code>.svg`.
- 14–18 lines → 50–60 s. Speakers rotate: 'q' Qasim, 'h' Huda, 'a' Aisha, 'all' everyone.
  Kids ask EACH OTHER questions (line ends with '?', wait 1.6) and the next line answers with
  a short chalk `board` text (≤ 16 characters). Start with a greeting; end with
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
