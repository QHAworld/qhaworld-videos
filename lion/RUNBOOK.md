# Lion Boss: how to make and schedule one episode
Owner: Zakir (QHA World). Slots: every day **09:00 and 17:00 Asia/Riyadh (+03:00)** on TikTok @qhaworld1 and YouTube "QHA World", through Buffer.
Photorealistic lion, fox and donkey in suits; Urdu voices; Urdu + English subtitles; 40-55 seconds; AI label always ON.
13:00 and 21:00 belong to another scheduled task (Ahmed ki Kahani). Never touch those posts.

Episode 7 (Late Again) was made by hand on 2026-12-09 and is scheduled for 2026-12-10 09:00. Never overwrite a video file that already exists on branch `lion-boss`: use the episode number from progress.json.

## 0. Is there something to do?
Buffer organization `6b0b061041bf8785cd4a4f9a`, TikTok channel `6b0b06dc8541f09ecbd59235`, YouTube channel `6b0b070f8541f09ecbd593ca`.
`list_posts` (scheduled + sent): find the next FREE 09:00/17:00 slot that is at least 3.5 hours away. If 3 or more future 09:00/17:00 TikTok posts already exist, stop, nothing to make.
Buffer allows at most 10 scheduled posts per channel.

## 1. Set up (about 10 min)
Branch `lion-pipeline` of QHAworld/qhaworld-videos, folder `lion/`. `cd lion; nohup ./setup.sh > /tmp/setup.log 2>&1 &` and wait for `SETUP OK`.
The machine has 2 cores and 8 GB of memory: run ONE stage at a time, in the background with nohup, and check the log every few minutes with short waiting commands (a foreground command may last at most 10 minutes). Do not end the session while a stage is running. Every stage continues where it stopped if you run it again. The cloud machine can restart in the middle: if a stage's process is gone and its log has no `STAGE ... OK`, start the same stage again at once. The episode is only finished when both Buffer posts show `scheduled`.

## 2. Write the story
Pick an unused idea from IDEAS.md (or a better new one). Copy `episodes/ep02.json` to `episodes/epNN.json`. `slug`: `lion-boss-epNN`, `number`: NN. 10-12 shots:
- `who`: speaker b lion, f fox, d donkey, n narrator. `cast`: who is in the picture when the narrator speaks.
- `hi`: the line in Devanagari with Urdu words (this is what is spoken), `ur`: the same words in Urdu script, `en`: English subtitle. Short natural lines, 3-12 words. Avoid one-word lines: the voice is clearer with 3 words or more.
- `ex` emotion .5 calm to .9 strong. `mood` music: fun, angry, sly, happy, calm, tense, shock, win. `sfx`: thud clap crowd phone type snore cups.
- `img`: what the character does (the look is added automatically; whole prompt must stay under 77 tokens). One character per picture. For talking shots describe a calm, serious or sad face and do NOT use the words mouth, smirk or shout (they give a roaring open mouth): the mouth is animated later. `move`: the movement for the video model.
- Last shot: narrator says مزے دار کہانیوں کے لیے، ہمیں فالو کریں!

## 3. Stages: `python3 film.py episodes/epNN.json <stage>` (files appear in /home/claude/lionwork/<slug>/)
1. `voices` (~15 min) prints a score per line (what speech recognition heard compared with `ur`). Below .75, or a changed meaning: reword the line or add `"more": 2` to the shot, delete its raw/ID_*.wav if reworded, run again. `"take": N` forces a take.
2. `images` (~25 min) two pictures per shot. LOOK at images.jpg. Set `"pick": "a"` or `"b"` in each shot. Reject extra limbs, wrong animal, two heads. To redo: change `img` or add `"seed": 5`, delete im/ID_*.png, run again.
3. `clips` (~60-70 min) moving clips. 
4. `grid`: LOOK at each grid_ID.jpg of shots where a character speaks. Check the clip did not change shape; if only part is good, set `"use": [first,last]` frames; if bad, delete cl/ID.mp4, set `"vseed": 1`, run clips again.
   Where the mouth is closed or nearly closed, add `"mouth": {"k": {"0": [x,y,hw], "13": [...], ...}}`: for the frames in the grid, the CENTRE of the closed lip line in pixels of the 512-wide frame and half the mouth width (lion face close up ~45, medium ~34, fox ~32, donkey ~29). The image you see may be shown smaller than 1536 px wide: read positions from the red numbers, not from the display. Optional `c` lip curve (+ corners down, - smile), `h` opening (.5). If the character already talks clearly in the clip, leave `mouth` out. If the face turns sideways, only give keys for the frontal frames.
   The name tag and subtitles start at about y 550 of the 896-high frame: if a speaker's mouth sinks lower than about 540, they cover it. Use earlier frames (`use`) or another clip.
5. `preview`: LOOK at preview.jpg: the opening must sit exactly on the lips. Fix the keys until it does.
6. `render` (~18 min) full HD, then `finish`: LOOK at final.jpg. Check subtitles and pictures. To redo one shot delete hd/ID.mp4.
Fail-safe: if something cannot be fixed in reasonable time, leave the shot without `mouth`, or use the other picture. Do not publish a film with a broken or frightening picture.

## 4. Publish
1. Copy the film to branch `lion-boss`, `videos/lion-boss/lion-boss-epNN.mp4` (shallow clone, commit, push). The raw.githubusercontent.com link must return 200.
2. Buffer `create_post` for TikTok: schedulingType automatic, mode customScheduled, dueAt = slot with +03:00, text = Urdu hook + one English line + a question + hashtags (#lionboss #urdu #hindi #urdustory #funny #office #pakistan #QHAWorld #fyp #foryou), assets video url with metadata.thumbnailOffset, metadata {"tiktok":{"isAiGenerated":true}}.
3. The same for YouTube: metadata {"youtube":{"type":"short","title":"... #shorts" (max 100 characters),"categoryId":"1","privacy":"public","isAiGenerated":true,"madeForKids":false}}; the text also says "A short film made with AI pictures and AI voices."
4. Check both posts have status `scheduled` at the right time. Never use shareNow. Never post one episode twice.
5. Commit the episode file, IDEAS.md (move the story to Used) and progress.json to `lion-pipeline`.
If TikTok reports too many posts through the API: do not retry in a loop, tell the owner.

## Notes from earlier runs
- Buffer `upload_asset` fails with "requires additional permissions" (9 Dec 2026). `create_post` still accepts the link directly: assets [{"video":{"url":"https://raw.githubusercontent.com/..."}}].
- Golden balloons in a donkey picture turn into golden horns: leave balloons out of donkey shots.
- If the camera tilts down and the mouth sinks, change `vseed` AND write "sits still" / "stands still" in `move`.
- A painting with the character's own name in the prompt turns into a portrait of that animal: for a painting alone use cast "n" and the word "nobody" (ep06).
- If a picture is good except for hands at the bottom, crop it (zoom in about 1.4x, keeping the top) with PIL and save it under the same im/ name before clips (ep06 shot 08).
