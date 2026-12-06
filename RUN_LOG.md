# Run log: Zara Emotional Support Chatbot v1.0.0

Build date: Dec 5, 2026. Source of truth: ~/workspace/research/name-sheet-zara-emotional-support-chatbot.md (297 lines, 5 Claims all UNPROVEN at sheet time). Article read in full from LinkedIn (edition 155, May 6, 2023; 313 lines fetched): the nine affirmations were taken verbatim from the fetched article text, lines 199-203.

## Build steps

1. Read the name sheet in full and fetched the source article to recover the nine affirmations verbatim.
2. Implemented `zara_support/` (stdlib only): `sentiment.py` (built-in lexicon scorer plus optional VADER adapter that never downloads), `affirmations.py` (nine verbatim affirmations, nearest-key lookup, ties resolve to the lower key), `chatbot.py` (greeting, crisis note at startup and on self-harm language, non-medical disclaimer, loop ending on "bye" case-insensitively), `__main__.py` (`python -m zara_support`).
3. Demo: `demo/conversation.txt` (fresh scripted conversation, per the v1 default) and `demo/run_demo.py` (prints only, writes nothing). Recorded output as `demo/transcript.md`.
4. Tests: 32 tests across 5 files, all passing (`python3 -m unittest discover -s tests`, 0.589s).
5. Verified as a user would: ran the CLI with a piped conversation (negative, empty, positive, "BYE"), ran the demo, checked every reply is the nearest affirmation, checked nothing is stored or sent, checked clean exit on "bye".
6. Checked for em dashes across all shipped files: none found.
7. Created the GitHub repo, pushed, tagged v1.0.0, created the release.
8. Fresh-clone verification: cloned to /tmp, venv, install, tests and demo, all green.

## Measured results

- Demo: negative message -0.90 -> key -1 ("You are not alone. You are loved and supported."); neutral +0.00 -> key 0 ("You are amazing and wonderful. You have so many talents and gifts."); positive +0.75 -> key +0.75 ("You are confident and optimistic. You have a bright future ahead of you.").
- Fixture set: gibberish 0.00 -> neutral; mixed "sad but hopeful" 0.00 -> neutral; ordering negative < mixed < positive holds.
- Tests: 32 passed, 0 failed.
- Claim statuses at ship: 1 PROVEN, 2 PROVEN, 3 PROVEN, 4 PROVEN for this build's half, 5 UNPROVEN (no user study).

## Notes

- The book build's llama server on port 8080 was active during this run (devotional v0.6.6 build running); this build used only trivial local compute and did not touch it.
- No money spent, no trials, no email, no publishing outside this repo's release.
