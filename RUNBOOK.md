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

## Rotation: FOUR URDU STORY SERIES, one episode every hour (owner request 2026-12-01, replaces Urdu lessons)
Every run makes the next episode of the series whose turn it is: `state.json` `series.turn`, order
ali → kisan → hamza → zainab → ali … (`tools/series.py` ORDER). After posting set `series.turn` to the next one
and `series.<key>.next += 1`. Follow "Story series" below. (Urdu lessons, English lessons and 3D stories are
paused; their tools stay in the repo.)

## Story series (tools/series.py, owner request 2026-12-01: up to 720 episodes per series)
1. `key = series.turn`, `e = series[key].next`. Read `SERIES[key]` (premise, characters with look + voice, stages)
   and `series_logs/<key>.md` (one line per earlier episode). Current stage: `stage(key, e)`.
2. Write `films/<key>-ep<e:03d>/episode.json` (copy the shape of `films/kisan-ep001/episode.json`): `slug`, `lang: "ur"`,
   `series`, `episode`, `title` = SERIES title, `tagline` = 'قسط <Urdu number> — <short title>', `cast` = "series:<key>",
   `prompts` {shot: picture description – paste the character's `look` text into it}, `scenes` (2 scenes × 3–4 shots,
   12–14 short Urdu lines so the video is 35–60 s; open with a narrator line; `voiceover: true` for narrator lines and
   for wide shots, backs or side views), `ending` (two short lines, the last one "اگلی قسط: …"), `summary` (one English
   line), `caption`.
   INDIA + PAKISTAN (owner request 2026-12-01): every line also has a Roman Urdu version (simple spelling, e.g. "Abbu,
   main doctor banoon ga!"; kept in episode.json, no longer shown on screen – see ENGLISH SUBTITLES below). Use everyday Hindustani words understood in both countries (e.g. "school",
   "doctor", "pani"); avoid very Persian/Arabic-heavy words. `caption` = Urdu line + Roman Urdu line + one English
   line.
   ENGLISH SUBTITLES (owner request 2026-12-01: "speaking in Urdu but the subtitles in English for all videos"):
   every line is `[who, "<Urdu script>", "<Roman Urdu>", "<English subtitle>"]` and episode.json has `"subs": "en"`,
   `tagline_en` ('Episode <n> — <English short title>'), `ending_en` (two lines, the last "Next episode: …") and
   `card_en` next to each `card`. The voices still speak the Urdu line; the video shows ONLY the English line
   (natural, short English, keep Pakistani words like Abbu, Ammi, Insha'Allah, charpai). The series title stays in Urdu.
   Check frames: English subtitles readable.
   Story rules: continue exactly from the log; one small step of the stage per episode (stages are long – spread them
   out); warm, hopeful, honest hard work; problems allowed, sadness short; involve the parents/family where it fits;
   Pakistani Muslim family life shown respectfully (modest clothes, dupatta for women, NO bindi or Hindu jewellery);
   no violence, no romance beyond a respectful family marriage; no real brands or real people.
3. Pictures: `python3 -I tools/gen_shots.py films/<slug>/episode.json 3` (portraits are made square automatically –
   this avoids doubled faces; run again if it stops for time), then `--sheet` and LOOK at the sheet. For each shot copy
   the best candidate to `films/<slug>/<shot>.png`: one person per close-up, no doubled faces/limbs, no text, no
   forehead jewellery/bindi, the character matches the `look`. If all candidates of a shot are bad, delete them and
   make 3 more once; if still bad, reuse a good picture from the same episode or a wide shot with `voiceover`.
   No upscaling (too slow for hourly runs) – make_realfilm enlarges small pictures itself.
4. `python3 -I tools/make_realfilm.py films/<slug>/episode.json videos/<today>/ep<NNN>-<slug>.mp4`; check 30–75 s and
   look at 6 frames (Urdu subtitles readable, mouths on lips).
5. Append `<e>. <summary> (ep<NNN>)` to `series_logs/<key>.md`; history entry `"episode": "<key>-<e>"`, `"lang": "ur"`,
   `"youtube": "compilation"`; update `series` in state.json. Commit episode.json + chosen pictures (NOT cand/), the
   video, the log and state.json; push; check the raw link (200).
6. Post right away on Instagram (Reel) and TikTok through Buffer (shareNow), `isAiGenerated: true`; text = caption +
   "A short film made with AI pictures and AI voices." + the series tags (they include #hindi #urdu #india #pakistan).
   Note: TikTok is still banned in India, so Indian viewers come through Instagram and YouTube.
7. YouTube compilations: one series per compilation (all clips `<key>-…`), `madeForKids: false`, title
   "<SERIES title> | <English title> | episodes X–Y | QHA World".

## Urdu lessons (PAUSED 2026-12-01 – only used if the owner asks for lessons again)
- Extra setup: download the two Urdu voices (MIT licence) next to the English one:
  ```
  cd /home/claude/voices
  for v in aegis_female fasih; do for f in ur_PK-$v-medium.onnx ur_PK-$v-medium.onnx.json; do
    [ -s $f ] || curl -sfL -o $f https://huggingface.co/rhasspy/piper-voices/resolve/main/ur/ur_PK/$v/medium/$f
  done; done
  ```
- TOPIC PLAN (720 episodes = one month, owner request 2026-12-01): `tools/urdu_plan.py` `PLAN` lists 720 topics
  `(category, topic)`. When writing a new Urdu episode, take `PLAN[ur_plan_next]` (state.json), then set
  `ur_plan_next += 1`. If that topic was already made (English or Urdu), take the next one. Alphabet episodes show the
  letter and 3 words on the board; number episodes count props (e.g. '1f34ex5'); quiz episodes ask 5 questions about
  that category. When the plan is finished, tell the owner in the report and choose new topics yourself.
- `k = friends_ur_next` (state.json). Script: `tools/friends.py` → `FRIENDS_UR[k]`. If `k >= len(FRIENDS_UR)`, WRITE
  ONE NEW Urdu episode (same shape, `'lang': 'ur'`) on a BRAND-NEW topic: never one already done in English or
  in Urdu (check every slug and topic in FRIENDS and FRIENDS_UR – owner request 2026-12-01: no Urdu versions of
  English episodes). Write natural, simple Pakistani Urdu for small children in Urdu script, questions end with
  `؟`, board text ≤ 16 characters in Urdu, start with "السلام علیکم" and end with
  `('all', "اللہ حافظ! پھر ملیں گے!", None, 0.6, None)`. Title "QHA Friends Urdu: <Urdu topic>"; caption in
  Urdu plus one short English line; tags include #urdu #urdukids #QHAWorld.
- Video: `python3 -I tools/make_friends.py k videos/<today>/ep<NNN>-friends-ur-<slug>.mp4 --lang ur`
  (post text: `friends_episode(k, 'ur')`). Check frames: Urdu text right-to-left and readable.
- state.json: `friends_ur_next = k + 1`; history entry `"episode": "friends-ur-<k>"`, `"lang": "ur"`.
  `isAiGenerated: false` (drawn, not AI pictures), like English QHA Friends episodes.

## (OLD – replaced by "Story series" above; do not follow) "Ali ka Safar" first plan
One episode a day, realistic film style, Urdu. Ali grows up: village → school (friends BILAL – cheerful, funny,
loves cricket – and USMAN – quiet, clever, glasses) → college → university → job → giving back.
1. `e = ali_next` (state.json). Outline: `tools/films.py` `ALI_SERIES[e-1]` (if past the end, continue the story
   yourself in the same spirit and say so). Voices: `UR_CAST` (child voices until college, grown-up voices after).
2. Write the episode as a new `REAL_FILMS` entry (slug `ali-epNN`, `'lang': 'ur'`, title 'علی کا سفر',
   tagline 'قسط <Urdu number> — <short title>') with 2 scenes × 3–4 shots, 11–13 short Urdu lines (35–55 s), a
   narrator line to open, and an `ending` of two short lines (the last one names the next episode). Warm and
   hopeful; sad moments only briefly; Pakistani Muslim family life shown respectfully (no bindi or Hindu jewellery;
   modest clothes; dupatta for women). Keep faces looking at the camera for speaking shots; use `voiceover: True`
   for narrator lines and for shots seen from behind or from the side.
3. Pictures: realistic SD-Turbo, 512x768, prompt prefix "cinematic film still, realistic photo, 35mm, warm
   natural light, detailed, " + one person per close-up (two-person pictures often fail). Keep Ali, Bilal and
   Usman described the same way every episode (age, clothes) so they stay recognisable. 2–3 candidates per
   shot; make a contact sheet and LOOK; reject doubled faces/limbs, text, wrong culture details.
4. Upscale the chosen shots 4x with Swin2SR (`caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr`, ~4 min each; tile in
   200-pixel strips) and save as JPEG quality 92 in `films/ali-epNN/<shot>.jpg`.
5. `python3 -I tools/make_realfilm.py <index in REAL_FILMS> videos/<today>/ep<NNN>-ali-epNN-<slug>.mp4`; check
   35–75 s and look at 6 frames (Urdu subtitles readable, mouths on lips).
6. state.json: `ali_next = e + 1`; history entry `"episode": "ali-<e>"`, `"lang": "ur"`, `"youtube": "compilation"`.
   Commit (films/ali-epNN, tools/films.py, the video, state.json), push, check the raw link (200).
7. Post right away on Instagram (Reel) and TikTok through Buffer (shareNow) with `isAiGenerated: true`; caption in
   Urdu + one English line, "A short film made with AI pictures and AI voices.", tags incl. #AliKaSafar #QHAWorld.
8. YouTube: no single video; "ali-" clips go only into their own compilations (never mixed with lessons),
   `madeForKids: false`, title "Ali ka Safar | علی کا سفر | episodes X–Y | QHA World".

## 3D story days (owner request, 2026-11-30) – Buffer run only
Every 3rd video is a "QHA Stories" 3D story (see "Rotation" above).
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
- **Buffer run** (task "QHA World video every hour (Buffer)", every hour, owner request 2026-12-01:
  "upload every hour on TikTok and Insta in Urdu"): steps 1–12 above, but post RIGHT AWAY instead of at an evening time:
  Buffer `mode: "shareNow"` on Instagram and TikTok only (no YouTube for single videos). Skip step 10 (best time). Every 3rd video is a 3D story (see "3D story days").
  **YouTube gets NO single videos any more – only 3 long compilations a day (see "YouTube compilations").**
  Record `"youtube": "compilation"` in the history entry. Keep each run under ~40 minutes; if the 3D-story
  picture step cannot finish, make a QHA Friends episode instead.

## YouTube compilations (owner request 2026-12-01)
YouTube gets 3 LONG videos a day, each joining the videos already posted on Instagram/TikTok. Do this in the
Buffer runs that start at 13:xx, 17:xx and 21:xx Asia/Riyadh, AFTER the normal video of that run is posted.
1. Clips = `history` entries (oldest first) whose `file` exists, whose `episode` does not start with `film-`, and
   that have no `compiled_in` field yet. Use at most 8; if fewer than 2, skip the compilation and say so.
   ONE LANGUAGE PER COMPILATION: take the language of the oldest uncompiled clip and use only clips of that
   language (Urdu = `"lang": "ur"`). For an Urdu compilation the YouTube title is
   "<Urdu topics> | Urdu for kids | QHA World" and the description starts in Urdu. The title-card line passed
   to make_compilation.py must be in English letters (e.g. "Urdu: Fruit Colors & more") – its font has no Urdu.
2. `python3 -I tools/make_compilation.py videos/<today>/comp<NN>-<today>.mp4 "<title line>" <clip files...>`
   (NN = number of compilations so far + 1, zero-padded to 2; title line ≤ 46 characters, e.g. "Fruit Colors,
   The Rainy Day & more"). It makes a WIDE 1920x1080 video (so YouTube treats it as a normal long video, not a
   Short). Look at 3 frames.
3. YouTube title (≤ 100 chars): "<2–3 episode topics> & more | Learn with Qasim, Huda & Aisha | QHA World".
   Description: one friendly sentence, then the list of episode titles, then "New videos every day on QHA World!",
   the credit lines (Twemoji CC-BY 4.0; Piper TTS synthetic voices; "Pictures: made with AI (SD-Turbo)" if a
   story is included), and 5 hashtags incl. #QHAWorld. `madeForKids: true`, category Film & Animation,
   `isAiGenerated` true if any `story-` clip is included.
4. Commit + push the compilation; set `compiled_in` on each used history entry and append to
   `state.json` `compilations`: {"file", "date", "title", "clips": [...], "youtube": "<tool>"}. Check the raw link (200).
5. Post right away (publish now). Tool: Buffer `create_post` on the YouTube channel with
   `metadata.youtube.type: "regularVideo"` (title, categoryId "1", madeForKids true, privacy public,
   isAiGenerated) if Buffer has fewer than 2 YouTube posts today (count list_posts); otherwise ONE Metricool
   `createScheduledPost` with only youtube (`youtubeData.type: "video"`, category FILM_ANIMATION, madeForKids
   true, isAiGeneratedContent) a few minutes from now, if this month has fewer than 20 Metricool posts;
   otherwise skip and say so (the clips stay for the next compilation). Never post one compilation through two tools.
   (Make cannot be used: its free plan has a 5 MB file limit.)
- **Metricool run**: DISABLED 2026-12-01 (Instagram/TikTok now get a video every 2 hours; Metricool's 20 posts a
  month are kept for the third daily YouTube compilation).
- Both runs share `state.json`, so always `git pull` before reading it and push right after updating it.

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
