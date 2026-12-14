# Concept maker — runbook (one run = up to 3 concept reels, normally one whole concept)

Read first: concepts/CONCEPTS.md (rules + list), the ilal-voice skill (voice settings — follow exactly), storyreel/RUNBOOK.md
steps 7–10 (scenes, images, build, frame check). Never print, store or ask for any API key. ElevenLabs ~400–700 credits a reel,
ONE generation per reel, never a retry call (it charges again).

## 0. Lock
`git pull`. If concepts/maker.lock exists and is < 90 min old → stop. Else write the UTC time to it, commit, push.
Delete it (commit + push) when the run ends, whatever happened.

## 1. Pick
concepts/board.json: the first concept (list order) whose status is "todo" or "making" and has < 3 reels with status
"queued". Skip needs_hilal / needs_filming. Set it to "making". Plan the missing reels (k = 1..3), each a DIFFERENT subject.
Before generating anything for a reel, add {"k": k, "subject": "...", "status": "making", "date": "<UTC>"} and push
(so a parallel run can't duplicate it). If no concept is left → report "all AI-testable concepts made", stop.

## 2. Subject + script → concepts/<CID>_r<k>/script.json
- C1/C3/C4/C5: research with WebSearch; every fact must come from a major outlet or official source; keep 1–3 source URLs
  in script.json "sources". If you can't verify a fact, drop it. C2: an original family drama (one story, the 3 reels are
  parts 1–3; each part ends on a cliffhanger; part 1 alone must make sense). C6: Hilal answers ONE realistic follower
  question in first person ("واحد الأخ سولني…"), practical, balanced between men and women, ends on a debate question.
- Moroccan street DARIJA (ilal-voice text rules: no Latin letters, numbers and dates in Darija words, "…" for pauses).
  30–50 s spoken = about 450–700 characters, 8–14 short phrases. Phrase 1 = the hook (a shocking fact or a question),
  understandable with no context. End on a cliffhanger ("…شنو وقع من بعد؟ تبعو الجزء الجاي") or a debate question.
- script.json = {"cid","k","slug" (latin, short),"title" (top title, Darija, ≤6 words),"phrases":[{"t":...}],"sources":[...]}.

## 3. Voice
VOICE SETTING (Hilal, 14 Dec: default take "sounds a bit far from you"; multilingual v2 test "is shit"): use eleven_v4 with
voice_settings {"similarity": 0.95, "stability": 0.5}. creative_generate_speech can't set this, so: creative_create_flow →
creative_add_flow_node (node_type "tts", model_id eleven_v4, voice_id VZa0K5GwwOGE09GqMDa9, prompt = script,
model_parameters {"voice_settings": {"similarity": 0.95, "stability": 0.5}}) → creative_run_flow_nodes with
generations_count 1 (ONCE — never re-run to retry). Never multilingual v2, never tags, never effects.
prompt = the phrases' "t" joined with newlines. Keep the flow_id/generation_id in script.json. Wait ~30 s, then
creative_get_flow_run_status / creative_get_generations (never generate again) until you have the audio URL.
`bash explainer/engine/fetch.sh concepts/<CID>_r<k> '<audio url>'` → work/voice.mp3 + work/tr.json (Whisper times;
text comes back in MSA — use only the times). Duration must be 25–55 s; otherwise keep it if ≥ 22 s and fix the next script.

## 4. Scenes + images
FAST INTRO (Hilal, 14 Dec: "in the intro at least have a lil more images so it's dynamic — this example is a horrible start"):
the first ~12 s get a NEW image every 1.5–2.5 s (5–6 images: the hook line alone gets 1–2 images, the strongest, most
dramatic picture FIRST — never a calm establishing shot as frame 1). After the intro, a new image every 3–4 s, never one
image held > 5 s. So a 40 s reel = 12–15 scenes. Every image shows ACTION or a striking detail, not people standing still.
Scenes: one per phrase or half-phrase; "at" = segment start time from work/tr.json (first = 0). Short Darija
caption per scene (2–5 words). Characters and settings like storyreel/RUNBOOK.md step 7 (2–4 recurring characters with
distinctive outfits; for C4/C6 Hilal himself = "HILAL: a Moroccan man in his thirties with a short dark beard, black
hoodie" drawn in the same cartoon style; for C3 show the people/places of the business story; no logos, no text in images).
`bash tools/ai.sh images concepts/<CID>_r<k>/scenes.json concepts/<CID>_r<k>/work` (OpenAI via GitHub Actions only).
Look at the images; redo a scene only if clearly wrong (max 2 retries total).

## 5. Build + check
concepts/<CID>_r<k>/spec.json: {"audio":".../work/voice.mp3","video_id":"","video_title":"","title":<title>,
"pieces":[[0, <voice duration>]],"scenes":[...],"music":"music/suspense_<1-4>.mp3" (rotate),"cta":"follow",
"fast_open":true,"badge":<"الجزء 1/2/3" for C2 only>,"out":".../work/reel.mp4"} → `python3 storyreel/build.py <spec>`.
Grab frames at 0.5 s, the middle and the end slide and LOOK at them (text not clipped, captions readable, follow slide ok).

## 6. Queue + log
`bash tools/queue_add.sh <abs path>/work/reel.mp4 concept_<CID>_r<k>_<slug>` (≤ 45 MB). Never post yourself.
board.json: the reel → {"status":"queued","file":<queued name>,"seconds":..,"credits":..}; when the concept has 3 queued
→ concept status "testing". tools/clip_meta.json: {<file>: {"concept": CID, "test": "concept", "made": date}}.
Commit script.json, scenes.json, spec.json, board.json, clip_meta.json (NOT work/ files), push right after EACH reel.
Report one line per reel: concept, subject, seconds, credits. If ElevenLabs or OpenAI refuses (credits/quota/secret), stop
and report — never switch services.
