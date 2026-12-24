---
name: youtube-title-ideas-quick-pack
description: Paste your video topic, who it is for, the main point, a search keyword and the format; get back 5 YouTube title ideas in different angles with character counts. Missing facts are marked [FILL IN: ...], never invented.
when_to_use: When a creator has a video planned or filmed and wants quick title options in about two minutes, without invented numbers or results.
allowed-tools: []
version: 1.0.0
---

# YouTube Title Ideas Quick Pack

## What it does

Paste your video topic, who it is for, the one main point, the search
keyword viewers would type and the video format, and get back **5 title
ideas** (direct, how-to, mistake, question and beginner), each with a
**character count** and a note on whether it fits 60 characters before
phones may cut it off.

## Who it's for

YouTubers, Shorts creators, teachers and small channels who finish a
video and then stare at the title box. Nothing to install, no account:
paste text in, get finished title ideas back in about two minutes.

## How to use it

```text
topic: <what the video is about>
audience: <who the video is for>
main_point: <the one main point or result viewers get>
keyword: <the search keyword viewers would type>
format: <step-by-step tutorial, review, story...>
```

## Gated stages

1. **Stage 1 - intake.** Any missing field becomes a `[FILL IN: ...]`
   marker. Numbers, results and claims are never invented.
2. **Stage 2 - angles.** Five title angles are written from your own
   words: direct, how-to, mistake, question and beginner.
3. **Stage 3 - counts.** Every title gets an exact character count and a
   fits-60-characters flag, recomputed, not eyeballed.
4. **Stage 4 - next step.** The pack ends with the next step: for the
   full pack, the paid next step is **YouTube Title and Hook Pack ($5)**
   - 10 scored title options, spoken opening hooks and short thumbnail
   text for the same video.

## Hard rules

1. **Invent nothing.** No number, result, price or claim that was not in
   your input.
2. Titles come only from your topic, audience, main point, keyword and
   format - no clickbait promises the video does not make.
3. Character counts and the fits-60 flags are recomputed exactly.

## Example session

Input (fictional sample, `sample_data/sample_input.txt`): fixing a
leaking kitchen tap without a plumber, for first-time homeowners, main
point replace a worn washer with basic tools, keyword "fix a leaking
tap", format step-by-step tutorial. Output (verified dry run, full text
in `sample_data/expected_output.md`): **5 title ideas of 46, 64, 72, 95 and 97 characters; 1 of 5 fits 60 characters; 0 fill-ins**; validator 0 errors.
An input with only the topic produced 4 marked fill-ins instead of
invented facts, also 0 validator errors.

## How it works

Fixed title angles plus deterministic counting rules, no guesswork. The
package includes a Python 3 (standard library only) demo of the same
rules plus an independent validator that recomputes titles, counts and
fill-ins, and fails on any invented number or price.

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/titles.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/titles.json
# titles=5 fits_60=1 fill_ins=0 / 0 errors
```

## Honest limits

It writes titles from what you tell it; it does not watch your video,
check what is trending, promise clicks or views, or score the titles.
Replace every `[FILL IN: ...]` before publishing. Sample data is
fictional and labelled.

## License

MIT - see `LICENSE`.
