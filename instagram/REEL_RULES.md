# Reel rules (Ed, 2026-12-09, he must never have to repeat these)
0. FULL VOICE BY ED in every reel (Ed 2026-12-09). Build with skill voice-led-reel-build. Ed reads the script, you time the scenes to his words.
Law 1 of the project applies to the process: Ed's attention is the bottleneck. Check every rule yourself before sending.
1. Stranger test: viewer has zero context. Hook in 3 s says who/what/why.
2. One idea per scene. The law name is the biggest thing on screen (200 px+, bold). Explanation below in 90 px+ text.
3. Body text never below 90 px (1080x1920). Quotes: max 5 lines, 106 px+, the punchline in full ink, the lead-in in grey.
4. Never put three equal lines of small text. Hierarchy by size, not by count.
5. Every picture must be readable at 360 px width. If it is thin, pale or small: redraw it bigger, do not ship it.
6. Safe zone: content between y 250 and y 1540 (Instagram UI covers top and bottom). Grid crop 3:4 for covers.
7. Contact-sheet QA at thumbnail size before sending: overflow, wipe in progress, contrast, safe zone.
8. Send one version with a 5-line note, not a stream of messages.
Build: /root/stage/v10/laws10.py (full-screen HTML scenes, frame by frame), copy in post3/.

## QA-Gate (Ed 2026-12-13, gilt IMMER, fuer jedes Reel)
Kein Reel geht an Ed, bevor ein blinder Reviewer ihn bestanden hat.
1. `python3 instagram/qa-gate/qa_pack.py <reel.mp4> <voice_and_caption.md>` baut das Paket (Frames, Meta, Sprechtext, Guidelines). Nur Reel + Sprechtext + Caption, keine Autorennotizen.
2. Frischen Subagenten starten (`sessions_spawn`, `context:"isolated"`, `runTimeoutSeconds` >= 7200). Task: `REEL_QA_GUIDELINES.md` im Paket lesen, jedes Frame ansehen, `verdict.json` schreiben. Nichts ueber Autor, Ziel oder fruehere Versionen verraten.
3. FAIL: kill_list und rewrite_brief umsetzen, neue Version bauen, NEUEN Reviewer mit neuem Paket (Session nie wiederverwenden). Maximal 4 Runden.
4. PASS (alle Gates >= 8, Hook >= 9, Schnitt >= 8,5, drei Ja-Antworten): erst dann an Ed. Handoff nennt Scores, Reviewer-Zitat (Hook-Eindruck, wen er es schicken wuerde) und `verdict.json`-Pfad.
5. Nach 4 Runden ohne PASS: Ed kurz die Top-3 kill_list nennen. Keine Reels ohne Gate schicken.
Kriterien: Hook in 3 s, Neugier bis zum Ende, Wert fuer Fremde, Save-Grund, Share-Grund, Beleg. Datei: `instagram/qa-gate/REEL_QA_GUIDELINES.md`.
