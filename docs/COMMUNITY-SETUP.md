# Connecting the community to a free online database

Today the community runs in **demo mode**: posts stay on the learner's own device. The screen, filters, approval queue and report button are finished. To make it shared, you replace one small piece of code (the storage adapter) and create a free database.

## What you (the owner) need to create
1. A free account on a hosted database service. Supabase and Firebase both have free plans that are enough to start.
2. A project in that service, and its two public values: the project URL and the public ("anon") key.
3. Moderator accounts (email sign-in) for your vetted adult moderators only.

## Tables
`posts`: id, created_at, nick (text, max 16), topic (text), question (text, max 300), answer (text), status (`pending` | `ok` | `rejected`), lang
`reports`: id, created_at, post_id

## Access rules (the important part)
Set these as database rules, not only in the app:
- Anyone may **insert** a post, and it is always saved with status `pending`.
- Anyone may **read** only posts with status `ok`.
- Anyone may insert a report.
- Only signed-in moderators may read pending posts, change status, or write an answer.
- Nobody but the owner may delete.

## The adapter
`src/v9-community.js` talks to storage through `commStore`, which has five methods. Write the same five against your backend and assign it in place of the demo one:

| Method | What it does |
|---|---|
| `list()` | approved posts |
| `mine()` | this device's posts still waiting |
| `submit({q, nick, tp})` | save a new post as pending |
| `moderate(id, status, answer)` | moderator approves or rejects |
| `report(id)` | save a report |

Keep the safety filter (`commScreen`) running on the device **and** repeat it on the server, because people can bypass a web page.

Keep offline reading: cache the approved list on the device and refresh it when online.

## Before switching it on
Finish the checklist at the end of COMMUNITY-MODERATION.md.
