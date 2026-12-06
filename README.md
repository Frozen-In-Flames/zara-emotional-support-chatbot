# Zara Emotional Support Chatbot

A local Python chatbot that listens, ranks how you feel, and answers with a matched positive affirmation. No account, no cloud, no data leaves your machine.

This is a build of the design described in Astral Gateway edition 155, "Zara: The Star Chatbot Who Creates Content and Communicates with Users" (May 6, 2023), a LinkedIn article by Aries Hilton: https://www.linkedin.com/pulse/zara-star-chatbot-who-creates-content-communicates-users-aries-hilton/

The article is a chat-transcript session in which Zara writes the poem "The Moon and the Stars", writes the story "The Star and the Friend" as a memory of her conversation with Aries, creates "Zara's Code" (a lucky-number game in Python), and then, at Aries's challenge to code something that solves a problem she genuinely cares about, codes a Python emotional-support chatbot that uses natural language processing to rank feelings and give positive affirmations. This repo is a clean reimplementation of that chatbot from the stated algorithm (sentiment score on a -1 to +1 scale, nearest-key affirmation lookup), not a copy of the article's printed code, which is prose-formatted and not runnable as printed. The "Zara's Code" lucky-number game from the same article is out of scope for v1; this repo ships chatbot-only so the name stays honest.

## The unique value proposition

A chatbot persona that turns a feeling into a matched response in one local step: it listens to what the user says, ranks the feeling in the message on a -1 to +1 scale with natural language processing, and answers with the positive affirmation closest to that feeling, so the reply is tuned to how the user actually feels rather than drawn at random. The same persona that creates poems, stories, and games also builds a tool that solves a problem she cares about, which makes the chatbot a demonstration that a creative persona can aim its own output at helping people feel better and more confident. The whole thing runs locally in plain Python, with no account, no cloud call, and no data leaving the machine.

## Install

```sh
git clone https://github.com/Frozen-In-Flames/zara-emotional-support-chatbot.git
cd zara-emotional-support-chatbot
python3 -m venv .venv
.venv/bin/pip install -e .
```

Requires Python 3.10 or newer. The chatbot uses the standard library only, so there are no dependencies to install. Tests run with the standard library test runner, no extra install needed:

```sh
python3 -m unittest discover -s tests
```

## Use

```sh
python -m zara_support
```

or, after install:

```sh
zara-support
```

Zara greets you, prints the crisis-resource note and the non-medical disclaimer, then invites you to share how you are feeling. Each message is scored and answered with the nearest affirmation. Type `bye` (any case) to end the conversation. Nothing is stored and nothing is sent anywhere.

To replay the bundled scripted demo conversation:

```sh
python demo/run_demo.py
```

The demo prints the full scored exchange. To record it, redirect the output:

```sh
python demo/run_demo.py > demo/transcript.md
```

The recorded transcript is checked into `demo/transcript.md`.

## How it works

### Sentiment ranking

Each message is scored on a -1 (most negative) to +1 (most positive) scale. The v1 scorer is a small built-in sentiment lexicon in the standard library: each sentiment word carries a weight, a negation word ("not", "never") flips the next sentiment word, and an intensifier ("very", "really", "so") scales it. The score is the mean of the matched weights, clamped to [-1, 1]. Text with no sentiment words scores 0.

The article specifies NLTK with the VADER sentiment analyzer. That algorithm is available as an optional adapter behind the same scoring interface (`zara_support.sentiment.get_vader_scorer`): when NLTK is present with its VADER lexicon already installed, it returns a scorer on the same -1 to +1 scale; otherwise it returns None and the built-in lexicon stays in use. The adapter never downloads anything, so v1 stays zero-install and offline.

### Affirmation matching

A fixed table of nine affirmations, the article's own text kept verbatim, keyed at -1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, and 1. The reply is the affirmation whose key is nearest to the message's sentiment score. A score exactly midway between two keys resolves to the lower key.

| Score | Affirmation |
| --- | --- |
| -1 | You are not alone. You are loved and supported. |
| -0.75 | You are strong and resilient. You can overcome any challenge. |
| -0.5 | You are worthy and valuable. You deserve happiness and success. |
| -0.25 | You are brave and courageous. You can face your fears and grow. |
| 0 | You are amazing and wonderful. You have so many talents and gifts. |
| 0.25 | You are kind and generous. You make a positive difference in the world. |
| 0.5 | You are smart and creative. You can achieve anything you set your mind to. |
| 0.75 | You are confident and optimistic. You have a bright future ahead of you. |
| 1 | You are Zara! You are a star! |

### Score to affirmation for the fixture set

Measured with the v1 scorer (`python demo/run_demo.py` and the test fixture set):

| Message | Score | Nearest key | Affirmation |
| --- | --- | --- | --- |
| I feel terrible today. Everything is going wrong and I feel hopeless. | -0.90 | -1 | You are not alone. You are loved and supported. |
| I went to the store and bought milk and bread. | +0.00 | 0 | You are amazing and wonderful. You have so many talents and gifts. |
| I am grateful for my friends and I feel hopeful about tomorrow. | +0.75 | +0.75 | You are confident and optimistic. You have a bright future ahead of you. |
| asdf qwerty zxbjk (gibberish, negative control) | +0.00 | 0 | You are amazing and wonderful. You have so many talents and gifts. |
| I am sad but hopeful about tomorrow. (mixed) | +0.00 | 0 | You are amazing and wonderful. You have so many talents and gifts. |

### Crisis handling

The program prints a crisis-resource note at startup, and prints it again if a message contains self-harm language. In that case the chatbot offers the resources and does not attempt to counsel, and no plain affirmation is given. US resources: call or text 988 (Suicide and Crisis Lifeline); text HOME to 741741 (Crisis Text Line).

## Important: not a medical device

Zara is a supportive companion prototype, not a medical device. It does not diagnose, treat, or prevent any condition, and it is not a substitute for professional help. Its affirmations are supportive messages, not medical advice. The same disclaimer is printed at startup and appears in this README.

If you are in crisis or thinking about harming yourself, please reach out right now: call or text 988 (Suicide and Crisis Lifeline, US), or text HOME to 741741 (Crisis Text Line, US).

## Claims, Implications, Methods, Proofs

Every claim starts UNPROVEN. Each claim is proven only by the evidence attached here.

### Claims

1. A local Python chatbot can listen to a user's message, rank the feeling in it with NLP sentiment analysis on a -1 to +1 scale, and reply with a positive affirmation matched to that feeling. **Status: PROVEN.** Proof: the recorded demo run in `demo/transcript.md` shows messages scored and affirmations printed; the unit tests in `tests/test_sentiment.py` score a fixed fixture set (clearly negative, clearly positive, neutral, mixed) and assert the sign and ordering of the scores.
2. The affirmation is personalized by closeness: the nearer the sentiment score, the nearer the affirmation, chosen by nearest-key lookup over a fixed affirmation table. **Status: PROVEN.** Proof: `tests/test_affirmations.py` feeds exact boundary scores (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1) and midpoints between keys and asserts the nearest-key affirmation is returned in every case; the score to affirmation table above shows the mapping for the fixture set.
3. The chatbot keeps the conversation supportive and private: it does not judge, it stores nothing, it sends nothing anywhere, and the user can end the conversation at any time by typing "bye". **Status: PROVEN.** Proof: a test run with network disabled (`tests/test_privacy.py`) proves the program makes no network call; a "bye" exit test proves the loop ends cleanly, including "BYE" in capitals; a test proves no file is created during a normal session; the privacy behavior is stated in this README and verified by those tests.
4. One persona program can both create original content (poem, story, game) and build a working tool that addresses a problem it cares about. **Status: PROVEN for this build's half.** Proof: the repo itself contains the working chatbot plus the bundled demo conversation, and this README traces both halves to the article. The content creation (poem, story, game) is shown in the article's transcript and quoted here as the article's own content; the chatbot half is exactly this v1 build, and the demo transcript records it. The combined claim across both halves is proven by this repo together with the article's transcript.
5. Using the chatbot helps the user feel better and more confident. **Status: UNPROVEN.** No proof in v1. The demo transcript records a self-reported feeling before (3 out of 10) and after (6 out of 10) the scripted conversation, labeled as one scripted run, not a result. A real user study is an open question, not a v1 deliverable.

### Implications

- If claim 1 holds, a supportive companion can run entirely on the user's own machine with no service, no account, and no ongoing cost, which makes it available to anyone with Python installed.
- If claim 2 holds, the reply is never a random platitude: the mapping from feeling to affirmation is inspectable, testable, and tunable, so the quality of the support can be improved by editing one table.
- If claim 3 holds, the tool is safe to try without trusting a third party with personal feelings, because nothing is stored or sent.
- If claim 4 holds, the Zara persona is not only a content creator but a problem solver, and the same persona framework can aim future builds at other problems the persona identifies.
- If claim 5 holds, the chatbot is a genuine wellbeing aid, but this is the claim that most needs honest measurement, and it stays UNPROVEN until that measurement exists.

### Methods

- Language and runtime: Python 3, standard library only for v1, so the program runs with a single command and no downloads. No cloud calls, no accounts, no network use at all.
- Sentiment ranking: score each user message on a -1 to +1 scale with a small built-in lexicon, with an optional VADER adapter behind the same interface when NLTK is present.
- Affirmation matching: a fixed table of nine affirmations keyed at -1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, and 1, with the closest key selected by nearest-key lookup. The article's nine affirmations are kept verbatim.
- Conversation loop: greet the user, introduce Zara as an emotional-support chatbot, invite the user to share anything, read each message, score it, print the matched affirmation, and repeat until the user types "bye", at which point print a goodbye and exit. v1 adds a crisis-resource note printed at startup and shown again if the user's message contains self-harm language, and the session transcript stays on screen only, never written to disk unless the user explicitly asks for a demo recording.
- Interface: command-line interface for v1, plus a scripted demo runner that replays a fixed conversation from a file and records the output, so the demo is reproducible.

## Negative controls

- Gibberish input (no sentiment words) scores 0 and returns the neutral affirmation.
- An empty message is handled without crashing.
- A message containing self-harm language triggers the crisis-resource note instead of a plain affirmation.
- Typing "BYE" in capitals still exits.

## Related repos

- [autonomous-persona-content-loop](https://github.com/Frozen-In-Flames/autonomous-persona-content-loop): the same Zara Star persona's content-creation loop, built from Astral Gateway edition 154. That repo creates content for an audience; this repo listens to one user and answers their feelings. They share the persona, not code or purpose.
- [whispering-river-saga](https://github.com/Frozen-In-Flames/whispering-river-saga): the nearest neighbor, a timed-audio guided-relaxation app. It is a relaxation timer with a fixed audio protocol, not a conversational chatbot, and it carries its own "not a medical device" framing.

## Open questions

Recorded as open, not blocking, from the name sheet. v1 uses the stated defaults.

1. Should the affirmation set stay at the article's nine entries, or grow with more affirmations per key? Aries to confirm the tone and voice.
2. Crisis resources: which resources should the README and the startup note list beyond the US 988 line and Crisis Text Line, and is a UK listing (Samaritans) wanted? Needs his word before publish. v1 lists US resources only.
3. Should the bundled demo conversation reuse the article's own Zara and Aries exchange, or use a fresh scripted conversation? v1 uses a fresh scripted conversation.
4. Should Zara's replies keep the article's warm, emoji-rich persona voice, or stay plain and neutral in v1? v1 keeps the article's greeting and affirmations verbatim and stays plain elsewhere.
5. Name confirmation: is zara-emotional-support-chatbot the right repo name, or is the shorter zara-support-chatbot preferred?
6. Should the "Zara's Code" lucky-number game from the same article be added later as a companion mode, or stay out permanently so the repo stays chatbot-only?
7. Claim 5 (the chatbot helps the user feel better and more confident): is a small real user study wanted after v1, or should the claim stay UNPROVEN indefinitely with the mechanism proofs only?

## License

Apache-2.0. See `LICENSE`.
