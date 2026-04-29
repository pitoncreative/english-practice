"""Count unique vocab items in the 4 source .docx files and compare to the app.

Heuristic: each line is a candidate. We strip the headword from definition-style
lines ("X - definition", "X: definition", "X — definition", "X. definition").
We skip lines that look like example sentences, lesson headers, exercises, or
are too long to be a vocab item.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from extract_docx import docx_to_text  # type: ignore

DOCX_DIR = Path(r"C:\Users\Admin\Desktop\Cursor\English")
DOCX_FILES = [
    "As much as I do.docx",
    "consistent.docx",
    "work book.docx",
    "Elevator Pitch and Speech.docx",
]

# Lines that are NOT vocabulary items
SKIP_PREFIXES = (
    "example:", "examples:", "lesson", "experience at coty",
    "synonyms for", "new word entirely", "irregularities in",
    "intensifiers.", "intensifiers make", "mitigators make",
    "coordinating conjunctions", "subordinating conjunctions",
    "paired conjunctions", "linking words", "ony syllable",
    "irregular:", "future simple", "future continuous",
    "future perfect", "be going to", "present continuous",
    "present simple", "present progressive", "present perfect",
    "past simple", "past continuous", "past perfect",
    "past progressive", "past simple:", "zero conditional",
    "first conditional", "second conditional", "third conditional",
    "infinitive", "gerund", "have / get", "let someone",
    "allow/permit", "make someone", "force/require",
    "the passive is used", "the passive",
    "hindword:", "lifehack", "the more",
    "ask for permission", "abstract uncountable", "shows possibility",
    "demonstrates one", "lack of ability", "lack permission",
    "deduction (used", "used to ask", "used to express",
    "used when", "used for ", "use infinitive", "use gerund",
    "but use infinitive", "using both", "follows an indirect",
    "follows a preposition", "both can be used",
    "infinitive is more", "the most important thing",
    "to learn languages",
    "before superlative", "geographical names", "titles, papers",
    "the first time mentioned", "instead of one",
    "used when the details", "when not to use",
    "names", "abstract", "exceptions:",
    "how to avoid articles", "-use ", "use a number",
    "-use a number", "-use my", "-use this",
    "positive question", "negative statement", "personal pronouns",
    "relative pronouns", "demonstrative pronouns", "reflexive pronouns",
    "possessive pronouns", "when use", "signal words",
    "subject + verb", "section at the supermarket",
    "in the kitchen", "eat and drinking", "food idioms",
    "work\" idioms", "of place", "adjectives with",
    "prepositions of time", "adjectives modify", "adverb modify",
    "adverbs modify", "comes \"before\"", "comes \"after\"",
    "sometimes followed", "comes before", "comes after",
    "so come", "such comes", "so and such", "too, too much",
    "enough", "affirmative sentence", "negative sentence",
    "subject(noun", "of, for, from",
    "■", "●", "of – used", "for - used", "from – used",
    "at  -", "in -", "on -", "since –", "ago –",
    "before –", "after –", "till/until", "by –",
    "when to use", "little details", "have to ", "must or have",
    "may/might", "should/had better",
    # Lesson 16 conjunction labels (workbook headers, not vocabulary)
    "for (", "and (", "nor (", "but (", "or (", "yet (", "so (",
    "although (", "because:", "if:", "though (", "unless (",
    "whether (", "while (", "since (", "after:",
    "both...and", "not only...but", "either...or", "neither...nor",
    "whether...or", "as/as", "as many/as", "rather/than",
    # Lesson 23 examples (long list of bare verb examples)
    "alex got", "matthew got", "josh ", "sarah is",
    # Workbook Lesson 21 passive examples
    "i water my", "they tore", "city council",
    "she hadn", "congress is", "they won", "the university",
    "the realtor",
    # Misc grammar-rule prefixes
    "subject + verb +",
    # Elevator Pitch project section names
    "adidas production transfer", "managing color cosmetics",
    "color cosmetics", "initiative tracker tool",
    "problem stock", "co-packing & packaging",
    # Junk
    "alarmnight_bot",
)

# Comma-separated grammar exercise lists ("A bit, slightly, a little, a bit")
COMMA_LIST = re.compile(r",.*,.*,")

LESSON_HEADERS = re.compile(r"^lesson\s+\d+\.?", re.I)
NUMBER_BULLET = re.compile(r"^[\d]+[\.\)]\s+")

# Markers that suggest a full example sentence rather than a vocab item.
SENTENCE_VERB_PATTERNS = re.compile(
    r"\b(is|are|was|were|has|have|had|will|would|could|should|"
    r"i'm|i'll|i've|i'd|we're|we'll|we've|we'd|"
    r"he's|she's|it's|they're|they've|"
    r"don't|doesn't|didn't|wasn't|weren't|isn't|aren't|hadn't|haven't|hasn't|won't|wouldn't|"
    r"my|your|his|her|our|their|this|that|these|those)\b",
    re.I,
)

# Grammar rule sentences and incomplete listing fragments
GRAMMAR_PATTERNS = re.compile(
    r"^(adjectives?|adverbs?|verbs?|nouns?|pronouns?|articles?|prepositions?|conjunctions?)\s+"
    r"(modify|describe|come|are used|used|express|is used|are placed|comes?|go|appear)",
    re.I,
)

UNCLOSED_PAREN = re.compile(r"\([^)]*$|\)[^(]*$")
LIST_FRAGMENT = re.compile(r"^[a-z]+/[a-z]+/[a-z]+", re.I)  # e.g. "may/might"
COMPARATIVE_LIST = re.compile(r"^[a-z]+\s*[/\-–]\s*[a-z]+\s*[/\-–]\s*[a-z]+", re.I)  # short – shorter – shortest

# Project section titles like "1. Adidas Production Transfer Project:"
PROJECT_HEADER = re.compile(r"^\d+\.\s+[A-Z].*:$")


def extract_headword(line: str) -> str | None:
    """Pull the headword from a definition-style line, or accept bare vocab."""
    line = line.strip()
    if not line:
        return None

    # Remove bullet markers
    line = re.sub(r"^[●○■\-–•·]\s*", "", line)
    line = re.sub(r"^\d+[\.\)]\s*", "", line)

    if not line:
        return None

    lower = line.lower()

    # Skip lesson titles / pedagogical scaffolding
    if LESSON_HEADERS.match(line):
        return None
    for p in SKIP_PREFIXES:
        if lower.startswith(p):
            return None

    # Quoted grammar rules
    if line.startswith('"') or line.startswith("“"):
        return None

    # Grammar rule statements: "Adjectives modify nouns", "Adverb modify verb"
    if GRAMMAR_PATTERNS.match(line):
        return None

    # Project headers: "1. Adidas Production Transfer Project:"
    if PROJECT_HEADER.match(line):
        return None

    # Lines with unclosed parens like "Although (but"
    if line.count("(") != line.count(")"):
        return None

    # Conjugation/comparative list lines: "short – shorter – shortest"
    if COMPARATIVE_LIST.match(line):
        return None

    # Slash-list fragments like "may/might"
    if LIST_FRAGMENT.match(line):
        return None

    # Comma-list grammar exercises
    if COMMA_LIST.search(line):
        return None

    # "Verbs like 'live'..." - skip explanations
    if "verbs like" in lower or "adjective + " in lower or "adj + " in lower:
        return None

    # Skip lines that are just headings of grammar topics
    if lower in {
        "infinitive", "gerund", "the", "a", "an",
        "personal pronouns", "future", "past", "present",
        "passive voice", "causatives", "modal verbs",
        "articles", "question tag", "pronouns",
        "countable & uncountable nouns", "prepositions",
        "food", "lifestyle", "comparative & superlatives",
        "very", "conjunctions and linking phrases",
        "work and job", "used to, be used to, get used to",
        "future continuous, future perfect, future perfect continuous",
        "passive voice", "causatives", "infinitive and gerund",
        "zero and first conditional", "second and third conditional",
        "mixed conditional", "i wish; i'd rather", "travel",
        "phrasal verb", "phrasal verbs",
        "dairy", "deli", "produce", "bakery", "meat",
        "elevator pitch",
    }:
        return None

    # Skip Lesson 13 comparative-form list items (single bare words)
    if " " not in line and lower in {
        "fast", "true", "big", "happy", "honest", "simple",
        "intelligent", "quickly", "short",
        "close", "daily", "weekly", "monthly", "yearly", "early",
        "fair", "fine", "free", "hard", "high", "late", "likely",
        "live", "long", "low", "right", "left", "straight", "wide",
        "wrong",
    }:
        return None

    # Definition-style: "Word - definition" / "Word – definition" / "Word: definition" /
    # "Word. Definition" / "Word, definition"
    head = line
    for sep in [" - ", " – ", " — ", " -  ", "—", ": "]:
        if sep in head:
            candidate = head.split(sep, 1)[0].strip(" .")
            if candidate and len(candidate.split()) <= 8:
                head = candidate
                break

    # Trim trailing punctuation and quotes (do NOT strip parens — they're meaningful)
    head = head.strip(" .;,?!\"'`“”‘’")
    # If parens are unbalanced after splitting, drop the line
    if head.count("(") != head.count(")"):
        return None

    if not head:
        return None

    word_count = len(head.split())

    # Filter sentences: long lines that look like sentences are skipped.
    if word_count > 7:
        return None

    # If the line is short (<=7 words) but contains a sentence-marker AND has more than 4 words,
    # it might be an example. We want to keep things like "out of the blue" (4 words) but
    # drop "I am not afraid".
    if SENTENCE_VERB_PATTERNS.search(head) and word_count >= 3:
        # Allow lines that are themselves the listed phrase (e.g., "I'm beat").
        # Heuristic: keep if it starts with "I'", "you'", or contains an idiom marker.
        if not (
            head.lower().startswith(("i'm", "i've", "i'll", "i'd",
                                     "you'", "we're", "let's",
                                     "don't", "what's", "that's",
                                     "it's", "he's", "she's"))
        ):
            return None

    # Filter pure punctuation / single short tokens that aren't real words
    if len(head) <= 1:
        return None

    return head


def normalize(s: str) -> str:
    """Normalize a vocab item for dedup / matching."""
    s = s.lower()
    s = re.sub(r"^to\s+", "", s)            # strip leading "to "
    s = re.sub(r"^a\s+", "", s)             # strip leading "a "
    s = re.sub(r"^the\s+", "", s)           # strip leading "the "
    s = re.sub(r"\(.*?\)", "", s)           # remove parenthetical
    s = re.sub(r"[^\w\s'-]", " ", s)        # punctuation → space
    s = re.sub(r"\s+", " ", s).strip()
    return s


def loose_normalize(s: str) -> str:
    """Even more aggressive: strip all whitespace too."""
    return normalize(s).replace(" ", "").replace("-", "").replace("'", "")


def load_app_vocab() -> tuple[set[str], set[str]]:
    """Return (flashcard_fronts, all_app_vocab) — the second includes quiz tokens."""
    cards = json.loads((ROOT / "data" / "flashcards.json").read_text(encoding="utf-8"))
    fronts: set[str] = set()
    for deck in cards["decks"]:
        for card in deck["cards"]:
            fronts.add(normalize(card["front"]))

    # Pull tokens from quiz options and explanations so words like 'gorgeous'
    # taught in quiz Lesson 14 count as 'in app'.
    quizzes = json.loads((ROOT / "data" / "quizzes.json").read_text(encoding="utf-8"))
    quiz_tokens: set[str] = set()
    for topic in quizzes["topics"]:
        for q in topic["questions"]:
            for opt in q["options"]:
                quiz_tokens.add(normalize(opt))
            for tok in re.findall(r"[A-Za-z']+", q.get("explanation", "")):
                quiz_tokens.add(tok.lower())

    return fronts, fronts | quiz_tokens


def is_in_app(key: str, fronts: set[str], all_app: set[str], loose_fronts: set[str]) -> bool:
    if key in fronts:
        return True
    if loose_normalize(key) in loose_fronts:
        return True
    if " " in key:
        for front in fronts:
            if (key in front and len(key) >= 5) or (front in key and len(front) >= 5):
                return True
    if " " not in key and key in all_app:
        return True
    return False


def main():
    fronts, all_app = load_app_vocab()
    loose_fronts = {loose_normalize(f) for f in fronts}
    print(f"App flashcard fronts (unique):           {len(fronts)}")
    print(f"App total vocab incl. quiz tokens:       {len(all_app)}")
    print()

    all_items: dict[str, str] = {}   # normalized -> first-seen original
    per_file_counts: list[tuple[str, int]] = []

    for fname in DOCX_FILES:
        text = docx_to_text(DOCX_DIR / fname)
        seen_in_file = 0
        for raw_line in text.splitlines():
            head = extract_headword(raw_line)
            if not head:
                continue
            key = normalize(head)
            if not key:
                continue
            if key not in all_items:
                all_items[key] = head
                seen_in_file += 1
        per_file_counts.append((fname, seen_in_file))

    # Split into in-app vs missing
    in_app: list[str] = []
    missing: list[str] = []
    for key, original in all_items.items():
        if is_in_app(key, fronts, all_app, loose_fronts):
            in_app.append(original)
        else:
            missing.append(original)

    print("=== Per-file unique items contributed (after filter) ===")
    for fname, n in per_file_counts:
        print(f"  {fname:<35} {n}")
    print()
    print(f"=== Totals ===")
    print(f"Unique vocab items across 4 docx files:        {len(all_items)}")
    print(f"  Already in app (flashcards or quiz):         {len(in_app)}")
    print(f"  NOT in app:                                  {len(missing)}")
    print()
    print("=== Sample of missing items (first 25, alphabetical) ===")
    for m in sorted(missing, key=lambda s: s.lower())[:25]:
        print(f"  - {m}")

    out = ROOT / "scripts" / "_extracted" / "missing_from_app.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(sorted(missing, key=lambda s: s.lower())), encoding="utf-8")
    print()
    print(f"Full missing list written to: {out}")


if __name__ == "__main__":
    main()
