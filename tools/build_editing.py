"""Rebuild the offline examples from the Markdown writing guide."""
import json
import re
from pathlib import Path


LIBRARY = Path(__file__).resolve().parents[1] / "lab-paper-writer/library"
ONLINE = "https://github.com/FqWan24/lab-paper-writer/blob/main/lab-paper-writer/library/references/"
CARD = re.compile(
    r'^<a name="q(\d+)"></a>\n\n### \1 (.+)\n\n(.+)\n\n'
    r'\*\*改前\*\*\n\n> (.+)\n\n\*\*改后\*\*\n\n> (.+)\n\n'
    r'\*\*这样问\*\*　(.+)\n\n\[对读 · (.+?)\]\(([^)]+)\)', re.M
)


def read_cases(text):
    cards = []
    for m in CARD.finditer(text):
        number, title, action, before, after, prompt, source, path = m.groups()
        group = text[:m.start()].rsplit("\n## ", 1)[1].splitlines()[0]
        if not (LIBRARY / "references" / path.partition("#")[0]).is_file():
            raise ValueError(f"Missing reading for {number}: {path}")
        cards.append(dict(id=number, group=group, title=title, action=action,
                          before=before, after=after, prompt=prompt,
                          source=source, link=ONLINE + path))
    if not cards or len(cards) != text.count('<a name="q'):
        raise ValueError("Incomplete guide. Check Markdown field and paragraph spacing.")
    if [c["id"] for c in cards] != [f"{n:02}" for n in range(1, len(cards) + 1)]:
        raise ValueError("Expected sequential question numbers.")
    return cards


def main():
    cases = read_cases((LIBRARY / "references/editing.md").read_text(encoding="utf-8"))
    data = json.dumps(cases, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    path = LIBRARY / "assets/editing.html"
    before, start, rest = path.read_text(encoding="utf-8").partition(
        '<script type="application/json" id="data">')
    _, end, after = rest.partition("</script>")
    if not start or not end:
        raise ValueError("Missing data section in the HTML file.")
    path.write_bytes((before + start + data + end + after).encode("utf-8"))
    print(f"Built {len(cases)} examples.")


if __name__ == "__main__":
    main()
