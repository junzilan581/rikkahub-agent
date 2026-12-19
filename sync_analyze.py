import os

files = [l.strip() for l in open('conflicts.txt') if l.strip()]
out = ["# Conflict analysis\n\n", f"Total conflicted files: {len(files)}\n\n"]
stats = []
for f in files:
    if not os.path.exists(f):
        stats.append((f, 0, 0, 0, 'missing'))
        continue
    lines = open(f, 'r', errors='replace').read().splitlines()
    hunks = []
    i = 0
    while i < len(lines):
        if lines[i].startswith('<<<<<<<'):
            j = i
            while j < len(lines) and not lines[j].startswith('>>>>>>>'):
                j += 1
            hunks.append((i, j))
            i = j + 1
        else:
            i += 1
    n = sum(j - i + 1 for i, j in hunks)
    stats.append((f, len(hunks), n, len(lines), 'ok'))

out.append("| file | hunks | conflict lines | total lines |\n|---|---|---|---|\n")
for f, h, c, t, s in sorted(stats, key=lambda x: -x[2]):
    out.append(f"| `{f}` | {h} | {c} | {t} |\n")

out.append("\n## Previews (first 2 hunks per file)\n")
for f, h, c, t, s in sorted(stats, key=lambda x: -x[2]):
    if s != 'ok' or h == 0:
        continue
    lines = open(f, 'r', errors='replace').read().splitlines()
    out.append(f"\n### {f} ({h} hunks, {c} lines)\n```diff\n")
    shown_hunks = 0
    i = 0
    while i < len(lines) and shown_hunks < 2:
        if lines[i].startswith('<<<<<<<'):
            j = i
            while j < len(lines) and not lines[j].startswith('>>>>>>>'):
                j += 1
            k = i
            while k <= min(j, len(lines) - 1):
                out.append(lines[k] + "\n")
                k += 1
            shown_hunks += 1
            i = j + 1
        else:
            i += 1
    out.append("```\n")

open('sync-analysis.md', 'w').write(''.join(out))
print('wrote analysis for', len(files), 'files')
