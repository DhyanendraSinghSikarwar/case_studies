"""Step 1. Cuts the pages into small pieces, one per heading. A long part is cut again between paragraphs."""
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 220      # words in one piece


def split_long(text, limit=LIMIT):
    """Cut between paragraphs, never inside one. The last paragraph is repeated in the next piece, so that no thread is lost."""
    parts, current = [], []
    for paragraph in [p for p in text.split("\n\n") if p.strip()]:
        if current and sum(len(p.split()) for p in current) + len(paragraph.split()) > limit:
            parts.append("\n\n".join(current))
            current = [current[-1]] if len(current[-1].split()) < 60 else []
        current.append(paragraph)
    return parts + ["\n\n".join(current)] if current else parts


def cut_page(file):
    path, buffer, pieces, in_code = [], [], [], False

    def close():
        text = "\n".join(buffer).strip()
        if len(text.split()) >= 5:
            for part in split_long(text):
                pieces.append({"page": file.stem, "heading": " > ".join(t for _, t in path), "text": part})
        buffer.clear()

    for line in file.read_text(encoding="utf-8").splitlines():
        in_code ^= line.startswith("```")
        found = None if in_code else re.match(r"(#{1,6})\s+(.+)", line)
        if found:
            close()
            level = len(found.group(1))
            path[:] = [p for p in path if p[0] < level] + [(level, found.group(2).strip("* "))]
        else:
            buffer.append(line)
    close()
    return pieces


def all_pieces():
    table = pd.DataFrame([p for file in sorted((ROOT / "data/pages").glob("*.md")) for p in cut_page(file)])
    table.insert(0, "id", range(1, len(table) + 1))
    table["words"] = table["text"].str.split().str.len()
    return table


if __name__ == "__main__":
    table = all_pieces()
    (ROOT / "outputs").mkdir(exist_ok=True)
    table.to_csv(ROOT / "outputs/01_pieces.csv", index=False)
    print(f"{table.page.nunique()} pages, {len(table)} pieces, {table.words.median():.0f} words in the middle piece, longest {table.words.max()}")
