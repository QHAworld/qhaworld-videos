# Daily run — make 1 Ahmed video and schedule it (QHA World TikTok)

**Schedule change 2026-12-14 (owner): ONE Ahmed episode per day at 09:00 Asia/Riyadh (+03:00) only.**
13:00 and 21:00 now belong to the separate Lion Boss task — never touch those slots. If 3 or more future 09:00 Ahmed posts are already scheduled, make nothing. Wherever this file says 13:00/21:00 or "2 videos", read: one video at 09:00.
Since 2026-12-16 renderd.py puts the end card after the last scene, so episodes may have 7-8 scenes (before, a 7th scene was overwritten by the end card). Keep the total 62-85 s.

Goal: every day two new episodes go out on TikTok @qhaworld1 via Buffer at **13:00 and 21:00 Asia/Riyadh (+03:00)**,
with the TikTok **AI-generated content** label on. Nothing else is posted.

**The run is only finished when both Buffer posts show `scheduled`.** Run every command in the foreground (setup ~1 min, each render ~2-4 min) and never end the turn before step 7: the 2026-12-07 run stopped after 2 minutes and made nothing.

The 09:00 and 17:00 slots belong to the Lion Boss task. Only 13:00 and 21:00 are yours.

## 1. Get the code
```
git clone --depth 1 -b pipeline https://github.com/QHAworld/qhaworld-videos pipe
cd pipe/pipeline && ./setup.sh
```
(Fonts come from GitHub, voices from Hugging Face. Pillow must have raqm; ffmpeg needs the rubberband filter.)

## 2. Decide what to make
- Read `PLAN.md` and `progress.json`. `progress.json` gives the next series/episode.
- Check Buffer first (`list_posts`, organization "My organization" id `6b0b061041bf8785cd4a4f9a`,
  TikTok channel id `6b0b06dc8541f09ecbd59235`, status scheduled). Find the latest scheduled/sent slot.
  Make the next 2 episodes for the next two FREE slots (13:00 / 21:00) that are still in the future.
  Never schedule two posts in the same slot. Buffer free plan allows max 10 scheduled posts — don't exceed it.
- If a series ends, start the next series in PLAN.md (Series 2 needs its 20-episode beat list written into PLAN.md first).

## 3. Write each episode file
Create `episodes/epNN_<slug>.py` (see `episodes/legacy_ep03_07.py` and `episodes/ep07_ahmed.py`):
```python
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *
def s1():
    c = interior("night"); lantern(c, 594, 1180)
    put(c, "mother", 320, 1820, 760, pose="open", mood="smile", look=10)
    put(c, "ahmed", 820, 1880, 800, wear="ahmed_kameez", mood="sad", look=-8)
    return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=8,
          next_ur="...", next_en="...", follow="Follow for Part 9",
          end_line="اگلی قسط میں دیکھیے، ...",
          caption="Urdu hook line + Roman Urdu line + one English sentence + 'Part N: ... 👇' + hashtags",
          scenes=[(s1, 1, [("mother", "اردو متن", None, "English subtitle"),
                           ("ahmed", "...", "spoken version without '...' (optional)", "...")]), ...])
```
Rules:
- 6 scenes, 2–3 lines each, total **62–75 s** (TikTok Creator Rewards only pays for videos of 1 minute or more —
  check the duration build.py prints; add a line or scene if it is under 62 s). First line must hook. Natural, simple Urdu.
- Speakers available: narrator, father, mother, teacher (female), master (male teacher), ahmed, friend.
  To add a new character: add a WEAR preset in scenes.py and a voice/label/colour in renderd.py
  (VOICES/LABEL/COLOR; voices: fasih = male, aegis = female, urdu_female = female; pitch via rubberband).
- Characters that speak must be drawn with `put(... )` using the same name as the speaker, so their mouth moves.
- Backgrounds in scenes.py: village_path(tod), interior(tod), courtyard_night(), brick_school(gov),
  classroom(exam), bus_stop(), lahore(). Write new ones in scenes.py when needed (office, hostel, wedding,
  hospital, construction site, factory, airport, Riyadh skyline...). Keep the flat, friendly style. Never draw
  real people, logos, or faces at holy sites.
- From episode 8 Ahmed is a young man: copy the two `renderd.VOICES[...]` lines from `episodes/ep08_ahmed.py`. Backgrounds also include hostel(tod), office() with desk(c) (speaker `clerk`), and phone_at_ear() for phone calls. About 17 lines give 62-66 s.
- Ahmed's height by age: child 540, 13y 680, 15y 740, adult 800+.

## 4. Render and check
```
python3 build.py episodes/epNN_slug.py      # ~2 min, prints the mp4 path
```
Pull 3–4 frames with ffmpeg and LOOK at them (text readable, characters not covered, no glitches).
Fix and re-render if needed.

## 5. Publish the files
Push the mp4s to branch `ahmed-series` folder `videos/<slug>/` of QHAworld/qhaworld-videos
(shallow clone that branch with `--depth 1`, copy, commit, push). Raw URL:
`https://raw.githubusercontent.com/QHAworld/qhaworld-videos/ahmed-series/videos/<slug>/<file>.mp4` — check it returns 200.

## 6. Schedule in Buffer
`create_post` with channelId `6b0b06dc8541f09ecbd59235`, schedulingType `automatic`, mode `customScheduled`,
dueAt like `2026-12-08T13:00:00+03:00`, text = the caption, assets = [{video:{url, metadata:{thumbnailOffset}}}],
metadata = {tiktok: {isAiGenerated: true, title: "<Series> – Qist N"}}. Confirm status is `scheduled`.

## 7. Save progress
Commit the new episode files, any scenes.py/renderd.py changes and the updated `progress.json`
(and PLAN.md "Used lessons") to branch `pipeline`.

## If something fails
TikTok "too many posts via API" errors: don't retry in a loop; leave the slot and tell the owner.
If anything blocks the run, send the owner a short message saying what failed.
