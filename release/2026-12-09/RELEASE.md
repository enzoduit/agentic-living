# Book release 2026-12-09 (LIVE 04:28 UTC, Ed approved 04:24 UTC)
Live: agentic-living.com/essay/ (+ images/day-rhythm.jpg), /downloads/AGENTIC_LIVING_QR.pdf (64 pages, QR cards), /downloads/agentic-living.epub.
Pages deployment 954c7c02 (project agentic-living-v3, `bash /root/stage/deploy_al.sh`, site-new staging). Rollback: previous files in /root/stage/backup-book-2026-12-09/ (essay/index.html, downloads/*) or the Pages dashboard (previous deployment).
Changes: see CHANGES.md (90-minute rhythm, new day picture, Three Ground Truths section, law tags on AGENT steps, table scroll fix in web essay) plus the PDF/EPUB now carry the 96% / 1,171 autonomy numbers consistently (the earlier patched PDF mixed 57%/728 and 1,171).
Rebuild recipe: `python3 /root/.openclaw/workspace/build_pdf_with_qr.py _combined.md AGENTIC_LIVING_QR.pdf --css book.css` (run from the draft folder so images/ resolves); EPUB: `pandoc _combined.md -o agentic-living.epub --resource-path=. --metadata title="Agentic Living: A Field Report from the Next Era" --metadata author="Enzo Duit" --metadata lang=en --split-level=2`.
Web essay: apply the changes to /root/stage/site-new/essay/index.html (it carries edits the home-v1 copy lacks), never overwrite it with the home-v1 file.
Not done: Instagram/LinkedIn/WhatsApp posts about the new version (Ed posts by hand).
