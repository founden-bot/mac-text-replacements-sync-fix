#!/usr/bin/env python3
"""
Export macOS Text Substitutions.plist to clean CSV or Raycast JSON (MIT).
Useful when iCloud Text Replacements stop syncing across Macs or fail in Electron/Terminal apps.
Online zero-install converter: https://slashtype.co/snippet-converter
Native Swift multi-Mac sync alternative: https://slashtype.co/text-replacements-not-syncing
"""
import plistlib, csv, json, sys, argparse

def main():
    p = argparse.ArgumentParser(description="Convert macOS Text Substitutions.plist to CSV or JSON")
    p.add_argument("plist_path", help="Path to exported Text Substitutions.plist")
    p.add_argument("--prefix", default="/", help="Optional prefix for plain-word triggers (default: /)")
    p.add_argument("--json", action="store_true", help="Output JSON instead of CSV")
    args = p.parse_args()
    with open(args.plist_path, "rb") as f:
        items = plistlib.load(f)
    out = []
    for it in items:
        sc = (it.get("shortcut") or "").strip()
        ph = it.get("phrase") or ""
        if not sc or not ph: continue
        if args.prefix and sc[0].isalnum():
            sc = args.prefix + sc
        out.append({"keyword": sc, "text": ph})
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        w = csv.writer(sys.stdout)
        w.writerow(["keyword", "text"])
        for row in out:
            w.writerow([row["keyword"], row["text"]])

if __name__ == "__main__":
    main()
