#!/usr/bin/env python3
"""Deterministic citability scorer for GEO content.

Scores heading-bounded content blocks of an HTML page for AI-citation
readiness on five dimensions: answer-block quality (30), self-containment
(25), structural readability (20), statistical density (15), and
uniqueness signals (10). Page score = mean of the top-5 block scores;
grades A >= 80, B >= 65, C >= 50, D >= 35, else F.

Derived from the citability_scorer.py methodology in
zubair-trabzada/geo-seo-claude (MIT License, (c) 2026 Zubair Trabzada,
commit 989cae01), ported to this repository's stdlib-only convention:
urllib + html.parser replace requests + BeautifulSoup, and a --file mode
was added for pre-publish local checks.

Usage:
  python3 scripts/citability_scorer.py <url>
  python3 scripts/citability_scorer.py --file <path/to/page.html>

Output: JSON with per-block scores, page score, grade distribution, and
the top/bottom 5 blocks. Use it as the before/after metric in
skills/geo/geo-content and as the citability sub-score input in
skills/geo/geo-monitoring.
"""

import json
import re
import sys
import urllib.request
from html.parser import HTMLParser

STRIP_TAGS = {"script", "style", "nav", "footer", "header", "aside", "form"}
SECTION_TAGS = {"h1", "h2", "h3", "h4"}
CONTENT_TAGS = {"p", "ul", "ol", "table"}

DEFINITION_PATTERNS = [
    r"\b\w+\s+is\s+(?:a|an|the)\s",
    r"\b\w+\s+refers?\s+to\s",
    r"\b\w+\s+means?\s",
    r"\b\w+\s+(?:can be |are )?defined\s+as\s",
    r"\bin\s+(?:simple|other)\s+(?:terms|words)\s*,",
]
ANSWER_SIGNALS = [r"\b(?:is|are|was|were|means?|refers?)\b", r"\d+%",
                  r"\$[\d,]+", r"\d+\s+(?:million|billion|thousand)"]
ATTRIBUTION_SIGNAL = (r"(?:according to|research shows|"
                      r"studies? (?:show|indicate|suggest|found)|"
                      r"data (?:shows|indicates|suggests))")
PRONOUN_RE = re.compile(
    r"\b(?:it|they|them|their|this|that|these|those|he|she|his|her)\b",
    re.IGNORECASE)
PROPER_NOUN_RE = re.compile(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b")
LIST_TRANSITIONS = (r"(?:first|second|third|finally|additionally|"
                    r"moreover|furthermore)")
NUMBERED_ITEM = r"(?:\d+[\.\)]\s|\b(?:step|tip|point)\s+\d+)"
YEAR_RE = re.compile(r"\b20(?:2[3-6]|1\d)\b")
SOURCE_PATTERNS = [
    r"(?:according to|per|from|by)\s+[A-Z]",
    r"(?:Gartner|Forrester|McKinsey|Harvard|Stanford|MIT|Google|"
    r"Microsoft|OpenAI|Anthropic)",
    r"\([A-Z][a-z]+(?:\s+\d{4})?\)",
]
ORIGINAL_DATA = (r"(?:our (?:research|study|data|analysis|survey|findings)|"
                 r"we (?:found|discovered|analyzed|surveyed|measured))")
CASE_STUDY = (r"(?:case study|for example|for instance|in practice|"
              r"real-world|hands-on)")


class PageTextParser(HTMLParser):
    """Collects heading-bounded content blocks from raw HTML."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.heading = "Introduction"
        self.paragraphs = []
        self._skip_depth = 0
        self._in_content = False
        self._buf = []

    def handle_starttag(self, tag, attrs):
        if tag in STRIP_TAGS:
            self._skip_depth += 1
            return
        if tag in SECTION_TAGS:
            self._flush_block()
            self._in_content = False
            self.heading = ""
        elif tag in CONTENT_TAGS:
            self._in_content = True
            self._buf = []

    def handle_endtag(self, tag):
        if tag in STRIP_TAGS:
            self._skip_depth = max(0, self._skip_depth - 1)
            return
        if tag in SECTION_TAGS:
            if not self.heading:
                self.heading = " ".join("".join(self._buf).split())
            self._buf = []
            self._in_content = False
        elif tag in CONTENT_TAGS:
            text = " ".join("".join(self._buf).split())
            if text and len(text.split()) >= 5:
                self.paragraphs.append(text)
            self._in_content = False
            self._buf = []

    def handle_data(self, data):
        if self._skip_depth == 0 and (self._in_content or
                                      self.heading == "" or
                                      not self.heading):
            self._buf.append(data)

    def _flush_block(self):
        if self.paragraphs:
            combined = " ".join(self.paragraphs)
            if len(combined.split()) >= 20:
                self.blocks.append({"heading": self.heading or
                                    "Introduction", "content": combined})
            self.paragraphs = []

    def finish(self):
        self._flush_block()


def split_sentences(text: str):
    return [s for s in re.split(r"[.!?]+", text) if s.strip()]


def score_passage(text: str, heading=None) -> dict:
    words = text.split()
    word_count = len(words)
    sentences = split_sentences(text)
    scores = {"answer_block_quality": 0, "self_containment": 0,
              "structural_readability": 0, "statistical_density": 0,
              "uniqueness_signals": 0}

    # 1. Answer-block quality (max 30)
    abq = 0
    for pattern in DEFINITION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            abq += 15
            break
    first_60 = " ".join(words[:60])
    if any(re.search(p, first_60, re.IGNORECASE) for p in ANSWER_SIGNALS):
        abq += 15
    if heading and heading.endswith("?"):
        abq += 10
    if sentences:
        short_clear = sum(1 for s in sentences if 5 <= len(s.split()) <= 25)
        abq += int((short_clear / len(sentences)) * 10)
    if re.search(ATTRIBUTION_SIGNAL, text, re.IGNORECASE):
        abq += 10
    scores["answer_block_quality"] = min(abq, 30)

    # 2. Self-containment (max 25)
    sc = 0
    if 134 <= word_count <= 167:
        sc += 10
    elif 100 <= word_count <= 200:
        sc += 7
    elif 80 <= word_count <= 250:
        sc += 4
    elif word_count < 30 or word_count > 400:
        sc += 0
    else:
        sc += 2
    if word_count > 0:
        ratio = len(PRONOUN_RE.findall(text)) / word_count
        if ratio < 0.02:
            sc += 8
        elif ratio < 0.04:
            sc += 5
        elif ratio < 0.06:
            sc += 3
    proper_nouns = len(PROPER_NOUN_RE.findall(text))
    if proper_nouns >= 3:
        sc += 7
    elif proper_nouns >= 1:
        sc += 4
    scores["self_containment"] = min(sc, 25)

    # 3. Structural readability (max 20)
    sr = 0
    if sentences:
        avg_len = word_count / len(sentences)
        if 10 <= avg_len <= 20:
            sr += 8
        elif 8 <= avg_len <= 25:
            sr += 5
        else:
            sr += 2
    if re.search(LIST_TRANSITIONS, text, re.IGNORECASE):
        sr += 4
    if re.search(NUMBERED_ITEM, text, re.IGNORECASE):
        sr += 4
    if "\n" in text:
        sr += 4
    scores["structural_readability"] = min(sr, 20)

    # 4. Statistical density (max 15)
    sd = 0
    sd += min(len(re.findall(r"\d+(?:\.\d+)?%", text)) * 3, 6)
    sd += min(len(re.findall(
        r"\$[\d,]+(?:\.\d+)?(?:\s*(?:million|billion|M|B|K))?", text)) * 3, 5)
    sd += min(len(re.findall(
        r"\b\d+(?:,\d{3})*(?:\.\d+)?\s+(?:users|customers|pages|sites|"
        r"companies|businesses|people|percent|times|x\b)", text,
        re.IGNORECASE)) * 2, 4)
    if YEAR_RE.search(text):
        sd += 2
    for pattern in SOURCE_PATTERNS:
        if re.search(pattern, text):
            sd += 2
    scores["statistical_density"] = min(sd, 15)

    # 5. Uniqueness signals (max 10)
    us = 0
    if re.search(ORIGINAL_DATA, text, re.IGNORECASE):
        us += 5
    if re.search(CASE_STUDY, text, re.IGNORECASE):
        us += 3
    if re.search(r"(?:using|with|via|through)\s+[A-Z][a-z]+", text):
        us += 2
    scores["uniqueness_signals"] = min(us, 10)

    total = sum(scores.values())
    if total >= 80:
        grade, label = "A", "Highly Citable"
    elif total >= 65:
        grade, label = "B", "Good Citability"
    elif total >= 50:
        grade, label = "C", "Moderate Citability"
    elif total >= 35:
        grade, label = "D", "Low Citability"
    else:
        grade, label = "F", "Poor Citability"
    return {"heading": heading, "word_count": word_count,
            "total_score": total, "grade": grade, "label": label,
            "breakdown": scores,
            "preview": " ".join(words[:30]) +
                       ("..." if word_count > 30 else "")}


def fetch_html(url: str) -> str:
    req = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0 (citability-scorer)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def analyze_html(html: str, source: str) -> dict:
    parser = PageTextParser()
    parser.feed(html)
    parser.finish()
    scored = [score_passage(b["content"], b["heading"])
              for b in parser.blocks]
    grade_dist = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for b in scored:
        grade_dist[b["grade"]] += 1
    if scored:
        page_score = round(sum(b["total_score"] for b in scored)
                           / len(scored), 1)
        top5 = sorted(scored, key=lambda x: x["total_score"],
                      reverse=True)[:5]
        bottom5 = sorted(scored, key=lambda x: x["total_score"])[:5]
        optimal = sum(1 for b in scored if 134 <= b["word_count"] <= 167)
    else:
        page_score, top5, bottom5, optimal = 0.0, [], [], 0
    return {"source": source, "total_blocks_analyzed": len(scored),
            "page_citability_score": page_score,
            "optimal_length_passages": optimal,
            "grade_distribution": grade_dist,
            "top_5_citable": top5, "bottom_5_citable": bottom5}


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    if args[0] == "--file":
        if len(args) < 2:
            print("Usage: citability_scorer.py --file <page.html>",
                  file=sys.stderr)
            return 1
        with open(args[1], encoding="utf-8", errors="replace") as f:
            html = f.read()
        source = args[1]
    else:
        source = args[0]
        html = fetch_html(source)
    print(json.dumps(analyze_html(html, source), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
