# TechQuest backlog

Ideas agreed with the owner but on hold. Nothing here is scheduled yet.

## App features (on hold, 23 Dec 2026)

1. **Beat the Bot**: adaptive quiz duel against a bot whose skill rises with the learner's; rating per exam. No AI service needed; runs in the browser.
2. **Certification readiness score**: one screen per exam ("Security+: 72% ready"), weakest objectives first, one button to practise them. Offline.
3. **AI help-desk role-play**: the AI plays a user with a broken device; the learner diagnoses it by chat and gets a score for troubleshooting and customer care. Needs an AI service (Claude API or Cloudflare Workers AI), a monthly spending cap, per-learner daily limits and filters suitable for minors.
4. **AI tutor grounded in the books**: "explain simpler", "why was I wrong?", "quiz me on chapter 5", in EN/PT/ES, answering only from TechQuest book text. Same requirements as item 3.
5. **Accounts and sync**: progress across devices, classes for teachers, leaderboards. Needs a backend and LGPD-compliant privacy rules for minors.
6. **Performance-based questions**: drag-and-drop and configuration tasks like CompTIA PBQs; "take it apart" mode for the hardware drawings.
7. **Photos**: free-licensed Wikimedia Commons photos next to the drawings, with credits. Waiting for the owner to allow thumb.wikimedia.org.

Rough AI cost estimates (Dec 2026 list prices): Claude Haiku 5.5 is US$0.10 per million input tokens and US$0.50 per million output tokens; about US$5 for 10,000 tutor questions, about US$8–10 for 1,000 role-play sessions. Workers AI includes 10,000 free Neurons a day.

## Approved by the owner (23 Dec 2026), to build next

8. **Offline books**: a "Download for offline" button per volume that saves the chapters and audio inside the app's own storage (Cache API / IndexedDB), never as loose files. Shows size first, can be removed, works with the book reader and the audiobook.
9. **Volume 1 appendices in the reader**: appendices A–E after the last chapter, in the contents and the Complete Edition.
10. **Search, highlights and notes in the book reader**: search the open book (or all 7), highlight a passage in colours, add a note, list them per book; stored on the device (and in backups).
11. **"Quiz me on this chapter"** at the end of each chapter in the reader: opens that chapter's review questions and quiz, then returns to the same page.

Declined: downloadable EPUB/PDF files of the volumes or the Complete Edition (piracy risk). The Complete Edition stays inside the app only.

## Done on 24 Dec 2026

- Item 1 Beat the Bot (#duel), item 2 Exam readiness score (#ready), item 6 hands-on drag-and-drop tasks (#pbq, 12 tasks).
- Item 7 Photos: Drawing/Photo switch with credits, loaded from Wikimedia Commons only on tap. First 3 photos (ch03-hdd, ch03-m2, ch04-psu) in src/v19-practice.js PHOTOS; more to add (Wikimedia rate-limits this workspace, so each photo is picked and its license checked by hand, or by a GitHub workflow the owner adds).
- Item 8 Offline books (other session). Item 9 Volume 1 appendices in the reader. Item 10 search, highlights and notes. Item 11 "Quiz me on this chapter".

## Content protection (raised 23 Dec 2026): revisit with the owner on Friday 25 Dec 2026

Proposed steps, in order:
1. Make the GitHub repository private (owner: Settings → General → Change visibility), then confirm Cloudflare Workers Builds still deploys.
2. Done 26 Dec 2026 (owner's decision): LICENSE changed from MIT to "All rights reserved" for code, books and audio. Ask a lawyer about copies already published under MIT. Before selling: replace the lesson "Think like a coder" (cdx), adapted from Code.org under a non-commercial license (CC BY-NC-SA 4.0), with an original one.
3. Harden the site: Cloudflare rate limiting and bot rules on /book/*, copyright notice in every chapter, a takedown process.
4. Later, with accounts (item 5): per-reader watermark.

Details:

- The GitHub repository is public and its LICENSE is MIT, which lets anyone copy and reuse everything in it, including the book manuscripts (book/) and the recorded audio. Options: make the repository private (Cloudflare Workers Builds can deploy from private repos), and/or license the books and audio separately as "All rights reserved" (keeping MIT for code only). Owner to decide; get legal advice on copies already published under MIT.
- Site hardening ideas: Cloudflare rate limiting and bot rules on /book/*, no bulk endpoints, per-user watermark once accounts exist (backlog 5), copyright notice in every chapter, takedown process for copies found online.
