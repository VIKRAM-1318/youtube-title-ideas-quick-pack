# YouTube Title Ideas Quick Pack

Paste your video topic, who it is for, the main point, a search keyword
and the format - get back 5 YouTube title ideas with character counts.
Free Agensi skill by Vikram R.

- Agensi: https://agensi.io/skills/youtube-title-ideas-quick-pack
- GitHub: https://github.com/VIKRAM-1318/youtube-title-ideas-quick-pack
- Paid next step: YouTube Title and Hook Pack ($5) - https://agensi.io/skills/youtube-title-and-hook-pack
- License: MIT

## What it does

Five title angles (direct, how-to, mistake, question, beginner) built
only from your own words, each with an exact character count and a
fits-60-characters flag. Missing facts become `[FILL IN: ...]` -
numbers, results and claims are never invented.

## Who it's for

YouTubers and small channels who want title options in about two
minutes. Paste text in, get finished ideas back. Nothing to install.

## Before / after (real verified sample)

Before (fictional sample, `sample_data/sample_input.txt`): topic fixing
a leaking kitchen tap without a plumber, audience first-time
homeowners, main point replace a worn washer with basic tools, keyword
"fix a leaking tap", format step-by-step tutorial.

After (verified dry run, `sample_data/expected_output.md`): 5 title ideas of 46, 64, 72, 95 and 97 characters; 1 of 5 fits 60 characters; 0 fill-ins.
The direct title "Fixing a leaking kitchen tap without a plumber" is
the one that fits 60 characters. Paste only the topic and the same run
marks 4 `[FILL IN: ...]` spots instead of inventing facts. An
independent validator recomputes titles, counts and fill-ins and fails
on invented numbers: 0 errors on both runs.

## Quick start

Paste the five labelled lines into any AI agent with this skill
installed via Agensi, or run the deterministic demo locally:

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/titles.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/titles.json
```

## What's included

| File | Purpose |
|---|---|
| `SKILL.md` | Agent instructions, gated stages, hard rules |
| `scripts/main_pipeline.py` | Deterministic title builder (stdlib only) |
| `scripts/validate_output.py` | Independent validator: counts, fill-ins, no invented numbers |
| `references/` | Title-angle decision matrix and failure modes |
| `templates/output_template.md` | Output scaffold, ends with the paid next step |
| `sample_data/` | Fictional labelled sample input + verified expected output |

## Honest limits

It does not watch your video, check trends, score titles or promise
clicks. Replace every `[FILL IN: ...]` before publishing. Sample data
is fictional and labelled.
