DAILY LEARNING LOOP (ilal reels — @_ilal_ main + @ilalstories lab). Repo /home/claude/ilal-reels (Crescent123/ilal-reels, PUBLIC; commit only with -c user.name=Hilal -c user.email=ilal-bot@users.noreply.github.com, plus the session's Co-Authored-By / Claude-Session trailers). Never print or commit keys. Never delete posts. NOTHING GOES PUBLIC WITHOUT HILAL'S EXPLICIT YES.

1. PULL DATA. git pull. @_ilal_: vidiq_instagram_owner_insights (reels mode, platformAccountId 28479362468423214). @ilalstories: vidiq_ig_profile_reels (plays only). Fill tools/snapshots.jsonl for every trial clip that reached 3/24/72/168 h (match clips via the post logs). Append followers for both accounts to tools/followers.jsonl.

2. ANALYZE. @_ilal_ 24 h median + 20K+/100K+ rate since 24 Nov vs earlier periods. Yesterday's clips at 24 h and today's at 3 h, both accounts, with titles. Short (20–30 s) vs long (44–54 s) with a p-value (H8). Check every active hypothesis in tools/HYPOTHESES.md against new data. Any story with a clip ≥40K at 24 h not yet on the RUNBOOK winner list → add it (storyreel/RUNBOOK.md, COPY THE WINNERS).

3. LAB DUTIES (tools/LAB.md). (a) APPROVE lab clips with ≥15K at 24 h (or top 2 of the day): mark "approved":true in tools/clip_meta.json, add their story to the winner list. (b) CAP RAMP: a day with no block → clean_days+1; every 3 clean days → cap+1; a block → cap−2, hold 7 days. Update tools/lab_state.json (append history). (c) Winners stock (tools/winners.json, WINNERS.md): a clip with 400K+ and a second proof joins; at 5 in stock, send Hilal the list and ASK — never publish.

4. DECIDE + APPLY. Change what the data supports (POSTER.md, POSTER_STORIES.md, RUNBOOK.md). Update tools/HYPOTHESES.md statuses (active/kept/dropped/parked) with the evidence. Add a dated entry at the top of tools/LEARNINGS.md. Never circle back to something already dropped. Commit and push.

5. Tell Hilal in a short, straight message (SendUserMessage): the numbers, what you approved, what you changed and why, your opinion. Showstoppers only beyond that. Then schedule tomorrow's run (send_later, 21:45 Toronto) carrying the text of tools/LOOP_PROMPT.md.
