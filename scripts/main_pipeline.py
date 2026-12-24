#!/usr/bin/env python3
"""YouTube Title Ideas Quick Pack - deterministic demo pipeline.
Parses labelled input lines and builds 5 title ideas with character counts.
Standard library only. Missing facts become [FILL IN: ...], never invented.
"""
import argparse, json, sys

ALIASES={"topic":"topic","video_topic":"topic","audience":"audience","who":"audience",
"main_point":"main_point","main point":"main_point","point":"main_point",
"keyword":"keyword","search_keyword":"keyword","format":"format","video_format":"format"}
FILL={"topic":"[FILL IN: what the video is about]",
"audience":"[FILL IN: who the video is for]",
"main_point":"[FILL IN: the one main point or result viewers get]",
"keyword":"[FILL IN: the search keyword viewers would type]",
"format":"[FILL IN: video format, e.g. step-by-step tutorial, review, story]"}
ORDER=("topic","audience","main_point","keyword","format")

def parse(text):
    fields={}
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith("#") or ":" not in line: continue
        key,value=line.split(":",1)
        key=ALIASES.get(key.strip().lower())
        if key and value.strip(): fields[key]=value.strip()
    return fields

def cap(s): return s[:1].upper()+s[1:]

def build(fields):
    v={k:fields.get(k,FILL[k]) for k in ORDER}
    titles=[
        ("Direct", cap(v["topic"])),
        ("How-to", f"How to {v['keyword']}: {v['main_point']}"),
        ("Mistake", f"The mistake to avoid when {v['topic']}"),
        ("Question", f"{cap(v['audience'])}, is {v['topic']} easier than you think?"),
        ("Beginner", f"{cap(v['topic'])} for {v['audience']}: a {v['format']}"),
    ]
    fill_ins=[FILL[k] for k in ORDER if k not in fields]
    return {"fields_present":sorted(fields),
      "titles":[{"angle":n,"text":t,"characters":len(t),"fits_60":len(t)<=60} for n,t in titles],
      "title_count":len(titles),
      "fits_60_count":sum(1 for _,t in titles if len(t)<=60),
      "fill_ins":fill_ins,"fill_in_count":len(fill_ins)}

def render(r):
    lines=["# YouTube Title Ideas Quick Pack","","## Title ideas",""]
    for t in r["titles"]:
        note="fits 60 characters" if t["fits_60"] else "over 60 characters - may be cut off on phones"
        lines+=[f"### {t['angle']} ({t['characters']} characters, {note})","",t["text"],""]
    lines+=[f"Titles that fit 60 characters: {r['fits_60_count']} of {r['title_count']}","",
      "## Fill-ins to replace",""]
    lines+=[f"- {f}" for f in r["fill_ins"]] or ["- None. Every field was supplied."]
    lines+=["","## Next step","",
      "Want the full pack? The paid next step is **YouTube Title and Hook Pack ($5)** - "
      "10 scored title options, spoken opening hooks and short thumbnail text for the same video.",""]
    return "\n".join(lines)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True)
    ap.add_argument("--json"); ap.add_argument("--markdown"); args=ap.parse_args()
    with open(args.input,encoding="utf-8") as fh: result=build(parse(fh.read()))
    md=render(result)
    if args.json:
        with open(args.json,"w",encoding="utf-8") as fh: json.dump(result,fh,indent=2)
    if args.markdown:
        with open(args.markdown,"w",encoding="utf-8") as fh: fh.write(md)
    print(md)
    print(f"titles={result['title_count']} fits_60={result['fits_60_count']} fill_ins={result['fill_in_count']}",file=sys.stderr)
if __name__=="__main__": main()
