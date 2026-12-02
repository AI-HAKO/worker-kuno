"""Write a pip requirements lock with all PyPI file hashes for pinned packages.
Usage: python lock.py <freeze-file> <out-file> [header lines...]"""
import json, sys, urllib.request

freeze, out, *header = sys.argv[1:]
lines = [f"# {h}" for h in header]
for raw in open(freeze):
    raw = raw.strip()
    if not raw or raw.startswith("#"):
        continue
    name, ver = raw.split("==")
    with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/{ver}/json") as r:
        data = json.load(r)
    hashes = sorted({u["digests"]["sha256"] for u in data["urls"]})
    lines.append(f"{name}=={ver} \\")
    lines += [f"    --hash=sha256:{h}" + (" \\" if i < len(hashes) - 1 else "")
              for i, h in enumerate(hashes)]
open(out, "w").write("\n".join(lines) + "\n")
print(f"{out}: {sum(1 for l in lines if '==' in l)} packages")
