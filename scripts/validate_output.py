#!/usr/bin/env python3
"""Independent validator: recomputes titles, counts and fill-ins."""
import argparse, json, re, sys
sys.path.insert(0,__file__.rsplit("/",1)[0])
from main_pipeline import parse, build, FILL, ORDER
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True); ap.add_argument("--json",required=True)
    args=ap.parse_args()
    fields=parse(open(args.input,encoding="utf-8").read())
    result=json.load(open(args.json,encoding="utf-8")); errors=[]
    expected=build(fields)
    if result!=expected: errors.append("output does not match recomputation from input")
    if [t["angle"] for t in result["titles"]]!=["Direct","How-to","Mistake","Question","Beginner"]:
        errors.append("title angles wrong")
    for t in result["titles"]:
        if t["characters"]!=len(t["text"]): errors.append(f"{t['angle']} character count wrong")
        if t["fits_60"]!=(len(t["text"])<=60): errors.append(f"{t['angle']} fits_60 flag wrong")
    missing=[k for k in ORDER if k not in fields]
    if result["fill_in_count"]!=len(missing): errors.append("fill-in count mismatch")
    blob=" ".join(t["text"] for t in result["titles"])
    # No invented numbers: every digit run in titles must come from input.
    raw=" ".join(fields.values())
    for token in re.findall(r"\d+",blob):
        if token not in raw: errors.append(f"invented number in output: {token}")
    for token in re.findall(r"[$\u20b9\u20ac\u00a3]\s?\d+|\d+\s?%\s?off",blob,flags=re.I):
        if token.replace(" ","") not in raw.replace(" ",""): errors.append(f"invented price/offer: {token}")
    if errors:
        print("VALIDATION FAILED"); [print("-",e) for e in errors]; sys.exit(1)
    print(f"0 errors: titles=5 fits_60={result['fits_60_count']} fill_ins={result['fill_in_count']}")
if __name__=="__main__": main()
