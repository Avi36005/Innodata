"""The format-lenient extraction view is secondary: it only rescues a reply that wraps valid JSON in prose."""
from ownership_factory.extraction import grade_extraction, lenient_text

GOLD = [("Delta", "Sable", 8000), ("Sable", "Moss", 3500)]
NAMES = ["Delta", "Moss", "Sable"]
BLOCK = '```json\n{"edges": [["Delta", "Sable", "80%"], ["Sable", "Moss", "35%"]]}\n```'


def test_prose_then_block_fails_strict_but_passes_lenient():
    raw = "Based on the provided diagram, here is the list:\n\n" + BLOCK
    assert grade_extraction(GOLD, raw, NAMES)["parse_status"] == "malformed_json"
    g = grade_extraction(GOLD, raw, NAMES, lenient=True)
    assert g["parse_status"] == "ok" and g["exact_graph"]


def test_lenient_never_reads_edges_from_prose():
    raw = "Delta owns 80% of Sable and Sable owns 35% of Moss."
    assert lenient_text(raw) is None
    assert grade_extraction(GOLD, raw, NAMES, lenient=True)["tp"] == 0


def test_lenient_takes_the_last_block_and_leaves_clean_replies_alone():
    wrong = '```json\n{"edges": [["Sable", "Delta", "80%"]]}\n```'
    raw = "Draft:\n" + wrong + "\nFinal:\n" + BLOCK
    assert grade_extraction(GOLD, raw, NAMES, lenient=True)["exact_graph"]
    bare = '{"edges": [["Delta", "Sable", "80%"]]}'
    assert grade_extraction(GOLD, bare, NAMES, lenient=True) == grade_extraction(GOLD, bare, NAMES)
