"""Editorial signals only. These metrics do not grade answers."""
import re
from collections import Counter, defaultdict
from itertools import combinations


def tokens(text):
    return re.findall(r"\w+", text.casefold())


def phrases(words, n):
    return set(zip(*(words[j:] for j in range(n))))


def signals(items, names):
    """Return recurring phrases, template families and candidate near matches."""
    fingerprints, repeated, inverted = (defaultdict(list) for _ in range(3))
    rows = {}
    for key, text in items:
        words = tokens(text)
        form = ["#" if w.isnumeric() else "_" if w in names else w for w in words]
        fingerprints[" ".join(form)].append(key)
        for seq in phrases(words, 8):
            repeated[" ".join(seq)].append(key)
        grams = phrases(form, 3)
        rows[key] = (set(words), grams)
        for gram in grams:
            inverted[gram].append(key)
    shared = Counter()
    for bucket in inverted.values():
        if 1 < len(bucket) <= 80:
            shared.update(combinations(bucket, 2))
    near = []
    for (a, b), overlap in shared.items():
        if overlap < 3:
            continue
        x, y = rows[a], rows[b]
        score = [len(i & j) / max(1, len(i | j)) for i, j in zip(x, y)]
        if score[1] >= .62 or min(score) >= .48:
            near.append((a, b))
    return {
        "templates": [ids for ids in fingerprints.values() if len(ids) > 1],
        "phrases": sorted((ids for ids in repeated.values() if len(ids) >= 8), key=len, reverse=True),
        "near": near,
    }
