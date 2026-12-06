# Contributing to TechQuest

Thanks for helping kids learn tech! 🙌

## Fix or improve a translation
1. Open `docs/translation-review.xlsx` to see every text in English, Português and Español side by side (the *Where* column shows the file area).
2. Find the same text in `src/` (search for the English words) and edit the Portuguese or Spanish string.
3. Keep HTML tags like `<b>` and `<code>` exactly as they are.

## Add a new language
Every text is an array `[en, pt, es]`. To add, for example, French, append a 4th item to every array, add `'fr'` to `LANGS` in `src/app.js`, and add `fr: 'fr-FR'` to `LANGTAG` in `src/features.js`. The translation sheet lists every string to translate.

## Add a module
Copy a module object in `src/content/` and give it a unique `id`. It needs:
- `lesson` cards
- an `act` (an activity type: `sort`, `match`, `order`, `terminal`, or a lab widget)
- a 3-question `quiz` where `a` is the index of the correct option. The app shuffles options when it shows them.

## Before you upload
Run `python build.py` and `node tests/e2e.js en` (also `pt`, `es`). Every module must still pass.

## Yearly content check
Open the app › 🍎 Teacher hub › **Content review** for the list of facts that change over time (OS versions, Wi-Fi standards, certification names, store fees).
