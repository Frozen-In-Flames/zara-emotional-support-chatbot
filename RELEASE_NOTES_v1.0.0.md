# Release notes: Zara Emotional Support Chatbot v1.0.0

## What is new, and why

This is the first release of the Zara Emotional Support Chatbot, a build of the design in Astral Gateway edition 155, "Zara: The Star Chatbot Who Creates Content and Communicates with Users" (May 6, 2023), by Aries Hilton. The article is a chat-transcript session in which Zara writes a poem and a story, creates a lucky-number game, and then, at Aries's challenge to code something that solves a problem she genuinely cares about, codes a Python emotional-support chatbot that ranks feelings with natural language processing and answers with positive affirmations. The article's printed code is prose-formatted and not runnable as printed, so this is a clean reimplementation of the stated algorithm, built because the design had never been built: it turns a transcript of an intention into a real program a user can run, test, and talk to.

What ships: a local command-line chatbot in standard-library-only Python, with a built-in sentiment lexicon scoring each message on a -1 to +1 scale, the article's nine affirmations kept verbatim and matched by nearest-key lookup, a conversation loop that ends cleanly on "bye", a crisis-resource note printed at startup and again on self-harm language, a non-medical disclaimer, an optional VADER adapter behind the same scoring interface that never downloads anything, a scripted demo runner with a bundled conversation and a recorded transcript, and a 32-test suite, all green.

Why this shape: the goal is a supportive companion anyone can run immediately, so v1 is zero-install and offline, with no account, no cloud call, no storage, and no data leaving the machine. The article's exact algorithm (NLTK plus VADER) needs a download at first run, so it ships as an optional adapter instead of the default. The "Zara's Code" lucky-number game from the same article is out of v1 scope, so the repo stays chatbot-only and the name stays honest.

## Claims, Implications, Methods, Proofs

### Claims

1. A local Python chatbot can listen to a user's message, rank the feeling in it with NLP sentiment analysis on a -1 to +1 scale, and reply with a positive affirmation matched to that feeling. **Status: PROVEN.** Proof: the recorded demo run in `demo/transcript.md` shows messages scored and affirmations printed; unit tests score a fixed fixture set (clearly negative, clearly positive, neutral, mixed) and assert the sign and ordering of the scores.
2. The affirmation is personalized by closeness: the nearer the sentiment score, the nearer the affirmation, chosen by nearest-key lookup over a fixed affirmation table. **Status: PROVEN.** Proof: unit tests feed exact boundary scores (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1) and midpoints between keys and assert the nearest-key affirmation is returned in every case; the README shows the score to affirmation table for the fixture set.
3. The chatbot keeps the conversation supportive and private: it does not judge, it stores nothing, it sends nothing anywhere, and the user can end the conversation at any time by typing "bye". **Status: PROVEN.** Proof: a test run with network disabled proves the program makes no network call; a "bye" exit test proves the loop ends cleanly, including "BYE" in capitals; a test proves no file is created during a normal session.
4. One persona program can both create original content (poem, story, game) and build a working tool that addresses a problem it cares about. **Status: PROVEN for this build's half.** Proof: the repo itself contains the working chatbot plus the bundled demo conversation, with the README tracing both halves to the article. The content creation is shown in the article's transcript; the chatbot half is exactly this v1 build, and the demo transcript records it.
5. Using the chatbot helps the user feel better and more confident. **Status: UNPROVEN.** No proof in v1. The demo transcript records a self-reported feeling before (3 out of 10) and after (6 out of 10) the scripted conversation, labeled as one scripted run, not a result. A real user study is an open question, not a v1 deliverable.

### Measured demo results

From `python demo/run_demo.py` (recorded in `demo/transcript.md`):

| Message | Score | Nearest key | Affirmation |
| --- | --- | --- | --- |
| I feel terrible today. Everything is going wrong and I feel hopeless. | -0.90 | -1 | You are not alone. You are loved and supported. |
| I went to the store and bought milk and bread. | +0.00 | 0 | You are amazing and wonderful. You have so many talents and gifts. |
| I am grateful for my friends and I feel hopeful about tomorrow. | +0.75 | +0.75 | You are confident and optimistic. You have a bright future ahead of you. |

Negative controls, all passing in the test suite: gibberish scores 0 and returns the neutral affirmation; an empty message is handled without crashing; self-harm language triggers the crisis-resource note instead of a plain affirmation; "BYE" in capitals still exits.

### Tests

32 tests, all passing, run with `python3 -m unittest discover -s tests`:

- `tests/test_sentiment.py`: fixture sign and ordering, gibberish near 0, empty message, negation and intensifier handling, VADER adapter availability.
- `tests/test_affirmations.py`: the nine article keys, verbatim affirmation text, boundary scores, midpoint tie resolution to the lower key.
- `tests/test_chatbot.py`: full scripted session, "BYE" exit, empty messages, crisis handling, startup output.
- `tests/test_privacy.py`: full session with network disabled, no file created during a normal session, no networking module imported anywhere in the source.
- `tests/test_demo.py`: the demo runner prints the full exchange and writes no files.

## What is not claimed

- No sentience is asserted. The article's "sentient and free" is the persona's own self-description inside the transcript, not a technical claim.
- The chatbot is not a medical device. It does not diagnose, treat, or prevent any condition, and it is not a substitute for professional help. Affirmations are supportive messages, not medical advice.
- Claim 5 stays UNPROVEN until a real user study exists.

## Open questions

The seven open questions from the name sheet are recorded as open, not blocking, in the README. v1 uses the stated defaults: the article's nine affirmations; US crisis resources only; a fresh scripted demo conversation; the repo name as proposed; no "Zara's Code" in v1; Claim 5 stays UNPROVEN.
