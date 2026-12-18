import math
import re
from collections import Counter
from pathlib import Path


def terms(text):
    stop = set("a an and are can do for how i in is it my of on the to what when where with".split())
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in stop]


class Index:
    def __init__(self, folder):
        self.rows = []
        self.df = Counter()
        for path in sorted(Path(folder).glob("*.md")):
            blocks = re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig"))
            for number, block in enumerate(blocks, 1):
                counts = Counter(terms(block))
                if counts:
                    self.rows.append((f"{path.name} §{number}", block.strip(), counts))
                    self.df.update(counts.keys())
        self.avg = sum(c.total() for _, _, c in self.rows) / max(len(self.rows), 1)

    def search(self, query, limit=3):
        keys = set(terms(query))
        hits = []
        for source, block, counts in self.rows:
            matches = keys & counts.keys()
            if not matches:
                continue
            norm = 1.5 * (0.25 + 0.75 * counts.total() / self.avg)
            score = sum(
                math.log((len(self.rows) + 1) / (self.df[w] + 0.5))
                * counts[w] * 2.5 / (counts[w] + norm) for w in sorted(matches)
            )
            hits.append((score, source, block))
        return sorted(hits, key=lambda row: -row[0])[:limit]


if __name__ == "__main__":
    import sys
    index = Index(Path(__file__).with_name("docs"))
    results = index.search(" ".join(sys.argv[1:]))
    for score, source, block in results:
        print(f"{source} [{score:.2f}]\n{block}")
    if not results:
        print("No matching passages")
