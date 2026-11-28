# Salvage pass — re-edit and re-score the stale story clips (Hilal, 28 Nov: "rescore all the unscored ones; before that,
# adjust any clips you can to make them better based on data; don't waste the images")

Target: every *_story_* file in trial-queue that the poster can't use — no tools/clip_meta.json entry, no "ws", ws < 5,
or a v4 hard reject that a cut can fix (wrong length, a name in the first 8 s). Skip files with "salvaged" set.
Oldest first. Up to 6 clips per run. No new images ever: we only cut, retitle and re-score the existing video.

Per clip:
1. Download https://raw.githubusercontent.com/Crescent123/ilal-reels/trial-queue/<file>. Transcribe it with
   `bash tools/ai.sh transcribe <raw url> work_<n>` (word timings) unless clip_meta already holds a transcript path.
   Look at frames at 0.5 s and every ~6 s (ffmpeg) to see who is on screen and the old title.
2. JUDGE with today's rules (storyreel/RUNBOOK.md "COPY THE WINNERS" + "WHAT WORKS", tools/HYPOTHESES.md):
   - DROP to TikTok (add the file to tools/tiktok_pool.json "files", set clip_meta "salvaged": "tiktok") when the clip is
     about "my wife"/girlfriend, the narrator's own wrongdoing, set abroad, school/party/money stories, twist/take/advice,
     or has no woman-of-the-family/house secret at all. Hard "never" content (minors in romance, sexual content) → neither
     pool: set "salvaged": "skip".
   - Otherwise RE-EDIT toward the winner formula:
     a) find the passage where the woman (sister, brother's wife, cousin, aunt, mom, mother-in-law, neighbour girl, boss's
        daughter…) does the VISIBLE odd act toward him; start on the sentence that names her + the act (no person's name
        in the first 8 s), end right before the reveal (cliffhanger). One continuous passage, voice only cut.
     b) length: 20–30 s by default (leaning ahead, H8); keep 44–54 s only if the passage can't stand alone shorter.
        Alternate short/long when both work so H8 keeps learning.
     c) new title = a question about what SHE did ("علاش …؟" / "شنو …؟"), ≤ 6 words, Darija only, no names.
     d) `python3 tools/reedit.py in.mp4 out.mp4 --start S --end E --title "…"` (cuts inside the body, keeps the end slide,
        covers the old title). Check one frame at ~2 s and the last 4 s.
3. SCORE the result: v4 items (tools/RUBRIC_V4.md, hard rejects) + "ws" with the current RUNBOOK weights. If ws < 5
   after the best re-edit → TikTok pool instead.
4. Queue it: `bash tools/queue_add.sh out.mp4 story_s<v4 total>_<youtube_id>_r<k>` (r = re-edit), then
   `bash tools/queue_rm.sh <old file>` (archives the original). clip_meta for the new file: usual fields + "salvaged": true,
   "from": "<old file>", "edit": {"start":S,"end":E,"title":"…"}; on the old file set "salvaged": "replaced".
5. Commit as `-c user.name=Hilal -c user.email=ilal-bot@users.noreply.github.com` and push after each clip (pull --rebase
   first). Log a one-line tally per run in tools/salvage_log.jsonl {"t","done","reedited","tiktok","skip","left"}.
When nothing is left, write "DONE" in tools/salvage_log.jsonl and end every later run with one line "salvage done".
