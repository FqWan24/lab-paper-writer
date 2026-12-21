"""Find places to reread in an English Markdown, LaTeX or plain-text draft. Read-only."""
import argparse
from collections import Counter
from pathlib import Path
import re
import statistics
import sys

# Breaks around display math are often just typesetting, not prose paragraphs.
DISPLAY = re.compile(
    r"\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|displaymath)\}"
    r".*?\\end\{\1\}|\\\[.*?\\\]|\$\$.*?\$\$", re.S)
BLOCKS = re.compile(
    r"\\begin\{(table\*?|figure\*?|algorithm\*?|thebibliography|verbatim|lstlisting)\}"
    r".*?\\end\{\1\}|^~~~.*?^~~~[^\n]*|^```.*?^```[^\n]*", re.M | re.S)
HEADER = re.compile(
    r"^\s*(?:#{1,6}\s+(.+)|\\(?:section|subsection|subsubsection|paragraph)\*?"
    r"(?:\[[^\]]*\])?\{([^{}]*)\}|\\(begin|end)\{abstract\})", re.I)
WORD = re.compile(r"[a-z0-9]+(?:[-’'‐‑][a-z0-9]+|\.\d+)*", re.I)
ANNOUNCE = re.compile(
    r"\b(?:as follows|it (?:is|can be) (?:worth noting|observed|seen) that|"
    r"the following (?:equation|formula)|in this (?:section|subsection),? we|"
    r"we (?:compute|calculate|obtain|define) (?:this|the) (?:count|quantity|score|value|number) as|"
    r"(?:demonstrat|show|validat|confirm)(?:es?|s|ing)? the effectiveness of)\b", re.I)


# These details often belong in the protocol. A number can also define the
# hypothesis, so only ask for review in the opening sections.
SETUP = re.compile(
    r"\b(?:\d[\d,]*(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|"
    r"twenty|thirty|forty|fifty|hundred|thousand)[ -]+"
    r"(?:(?:old|new|known|unknown|unseen|base|training|test|validation|labeled|random|"
    r"equally|represented|initial|additional|easier|harder|distinct)[ -]+){0,3}"
    r"(?:class(?:es)?|categor(?:y|ies)|tasks?|epochs?|iterations?|seeds?|runs?|"
    r"slots?|exemplars?|samples?|images?|examples?|instances?)\b|"
    r"\b(?:batch size|learning rate|random seed|buffer size|image resolution)"
    r"(?:\s+(?:of|is|was|to|at|set))*\s*[:=]?\s*\d", re.I)


def review_setting(sentence):
    match = SETUP.search(sentence)
    if not match:
        return None
    return (f"“{match[0]}” 若只交代实验配置，移到实验或图注。"
            "若它定义干预、比较范围或必要分母，则保留。")


def keep_lines(m):
    return "\n" * m.group().count("\n")


def math_token(m):
    body = re.sub(r"\\end\{[^}]+\}|\\\]|\$\$|\\label\{[^{}]*\}", "", m.group()).rstrip()
    punct = "." if body.endswith(".") else " "
    return " FORMULA" + punct + "\n\\ignorecomment" * m.group().count("\n")


def clean(text):
    text = re.sub(r"!\[[^]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\\(?:[a-zA-Z]*cite[a-zA-Z]*|label)\*?(?:\[[^\]]*\])*\{[^{}]*\}", "", text)
    text = re.sub(r"\\(?:[cC]ref|[eE]qref|[aA]utoref|ref|pageref)\{[^{}]*\}", "REF", text)
    text = re.sub(r"\[[\d,\s–-]+\]|\([^()]*\b(?:19|20)\d\d[a-z]?\b[^()]*\)", " ", text)
    # Retain literal counts in math mode so "$20$ classes" is reviewable.
    text = re.sub(r"(?<!\\)\$\s*([\d,]+)\s*\$|\\\(\s*([\d,]+)\s*\\\)",
                  lambda m: m[1] or m[2], text)
    text = re.sub(r"\\\(.*?\\\)|(?<!\\)\$.+?(?<!\\)\$", " SYMBOL ", text)
    text = re.sub(r"\\(?:textbf|textit|emph|underline|mathrm)\{([^{}]+)\}", r"\1", text)
    text = re.sub(r"\\(?:noindent|smallskip|medskip|bigskip|vspace\*?\{[^}]*\})", "", text)
    return " ".join(text.replace("~", " ").replace(r"\%", "%").split())


def paragraphs(raw, default):
    text = BLOCKS.sub(keep_lines, raw.replace("\r\n", "\n"))
    if r"\begin{document}" in text:
        pre, _, doc = text.partition(r"\begin{document}")
        text = "\n"*pre.count("\n") + doc.partition(r"\end{document}")[0]
    if re.search(r"\\(?:section|begin|subsection|paragraph|end)\b", text):
        # A whole LaTeX comment line is not a paragraph boundary.
        text = re.sub(r"(?m)^[ \t]*%[^\n]*", r"\\ignorecomment", text)
        text = re.sub(r"(?m)(?<!\\)%[^\n]*", "", text)
    # Preserve physical line numbers when the closing tag follows the last sentence.
    text = re.sub(r"(?m)(?<=\S)[ \t]*\\end\{abstract\}[ \t]*$", "", text)
    text = DISPLAY.sub(math_token, text)
    section, buf, start, blank = default, [], 0, False
    for i, raw_line in enumerate(text.splitlines()+["# End"], 1):
        line = raw_line.strip()
        if line.startswith(">"):
            line = line[1:].strip()
        if line.startswith(r"\ignorecomment"):
            line = line[len(r"\ignorecomment"):].strip()
            if not line:
                continue
        if not line or line == r"\par":
            blank = True
            continue
        head = HEADER.match(line)
        if not head and line.startswith(("|", r"\maketitle", r"\bibliography")):
            continue
        if not head and blank and buf:
            # Keep the equation with its lead-in and any grammatical continuation.
            if line.startswith("FORMULA") or (
                    buf[-1].endswith("FORMULA") and
                    re.match(r"^(?:where|with|in which|and|for|so that|denoting)\b", line)):
                blank = False
        if (head or blank) and buf:
            body = clean(" ".join(buf))
            stripped = re.sub(r"\\[A-Za-z]+\*?|FORMULA|SYMBOL|REF", "", body)
            if re.search("[A-Za-z]", stripped):
                yield section, start, body
            buf = []
        blank = False
        if head:
            section = head[1] or head[2] or ("Abstract" if head[3] == "begin" else default)
            section = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", section.strip())
            if section.lower() in ("references", "bibliography"):
                return
            line = line[head.end():].strip()
        if line:
            if not buf:
                start = i
            buf.append(line)


def sentences(text):
    def shield(m):
        return m.group().replace(".", "∎")
    text = re.sub(r"\b(?:i\.e|e\.g|et al|[Ff]igs?|[Ee]qs?|Sec|Tab|vs|Dr|Mr|Prof|No)\.",
                  shield, text)
    text = re.sub(r"\b[A-Z]\.(?=\s+[A-Z][a-z]{2,}\s+et al\b)", shield, text)
    parts = re.split(r"(?<=[.?!])\s+(?=[A-Z0-9(\\“])", text)
    return [s.replace("∎", ".") for s in parts if WORD.search(s)]


def diagnose(text):
    seq = sentences(text)
    tokens = [WORD.findall(s) for s in seq]
    sizes = [len(t) for t in tokens]
    hints = []
    if len(seq) == 1:
        hints.append("单句段，检查是否依赖相邻段才能说清")
    for j, (a, b) in enumerate(zip(sizes, sizes[1:]), 1):
        if max(a,b) <= 10:
            hints.append(f"S{j}–S{j+1} 连续短句，检查是否拆开同一事实")
    for j, (s, n) in enumerate(zip(seq, sizes), 1):
        if n >= 35:
            hints.append(f"S{j} 约{n}词，检查是否同时跨越几项判断")
        if ANNOUNCE.search(s) or ("FORMULA" in s and re.match(
                r"^(?:Specifically|Formally|In particular),? we (?:compute|define|calculate) ", s)):
            hints.append(f"S{j} 检查预告或评价能否让位给实际判断")
        if s.count("FORMULA") >= 2:
            hints.append(f"S{j} 多式相连，检查是否交代依赖")
    for j in range(len(tokens)-2):
        if len({t[0].lower() for t in tokens[j:j+3]}) == 1 and tokens[j][0].lower() not in ("a","the"):
            hints.append(f"S{j+1}–S{j+3} 连续同起句，区分有意对举与步骤清单")
            break
    return sizes, hints


def report(raw, section="Text"):
    data = list(paragraphs(raw, section))
    counts = Counter(label for label,_,_ in data)
    if not data:
        return "没有识别到英文正文，请传入正文所在的源文件。"
    notes = []
    for key, n in counts.items():
        expected = {"abstract":1,"introduction":4}.get(key.casefold())
        if expected and n != expected:
            notes.append(f"{key} 识别到{n}段。完整章节的组内默认写法为{expected}段，片段或指定模板另议。")
    for i, (label, num, txt) in enumerate(data, 1):
        sizes, hints = diagnose(txt)
        if label.casefold() in ("introduction", "intro", "abstract"):
            for j, s in enumerate(sentences(txt), 1):
                note = review_setting(s)
                if note:
                    hints.append(f"S{j} {note}")
        if sizes:
            notes.append(f"{label} · P{i} · L{num} · {len(sizes)}句 · 约{sum(sizes)}词 · 句长中位数{statistics.median(sizes):g}")
            notes.extend("  "+s for s in hints)
    notes.append("以上仅供回读。公式、引文、缩写和自定义命令会影响分句与计词，需核对实际行文。")
    return "\n".join(notes)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", help="UTF-8 file or - for standard input")
    ap.add_argument("--section", default="Text", help="default label for text without headings")
    args = ap.parse_args()
    try:
        raw = sys.stdin.read() if args.source == "-" else Path(args.source).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        ap.error(str(exc))
    print(report(raw, args.section))


if __name__ == "__main__":
    main()
