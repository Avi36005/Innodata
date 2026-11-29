"""Model-facing text (PROMPT_VERSION). Copied from the pack's reference file; never contains answers."""

from __future__ import annotations

from .schema import Scene, format_stake

IMAGE_INSTRUCTION = (
    "Read the attached diagram. An arrow points from the owner to the company it owns. Each edge label gives that "
    "owner's direct percentage in the company at the arrowhead. Only the relationships drawn count. Multiply "
    "fractions along a path. If the question asks for a total, add all contributing paths. Round a percentage once, "
    "at the end, to two decimal places."
)
TEXT_INSTRUCTION = (
    "Read the ownership list below. Each line names an owner, the company it owns and that owner's direct "
    "percentage in it. Only the relationships listed count. Multiply fractions along a path. If the question asks "
    "for a total, add all contributing paths. Round a percentage once, at the end, to two decimal places."
)
OUTPUT_CONTRACT = (
    'Return one JSON object with two fields. Put the percentage including its % sign or the company name in "answer". '
    'Put the supporting paths in "paths" as a list of lists of company names, ordered from owner to target. Include '
    'every contributing path requested. If the diagram cannot be read, put "unreadable" in "answer" and use an empty '
    'list for "paths".'
)


def image_prompt(question: str) -> str:
    return f"{IMAGE_INSTRUCTION}\nQuestion: {question}\n{OUTPUT_CONTRACT}"


def edge_list_text(scene: Scene) -> str:
    rows = sorted((scene.name(e.owner), scene.name(e.owned), format_stake(e.bp)) for e in scene.edges)
    return "\n".join(f"- {o} owns {p} of {c}" for o, c, p in rows)


def text_prompt(question: str, scene: Scene) -> str:
    contract = OUTPUT_CONTRACT.replace("If the diagram cannot be read", "If the list cannot be read")
    return f"{TEXT_INSTRUCTION}\nOwnership list:\n{edge_list_text(scene)}\nQuestion: {question}\n{contract}"


# ---- prompt 2.0 (compliance pack only; benchmark v1/v2 bundles keep prompt 1.0) ------------------
OUTPUT_CONTRACT_V2 = (
    'Return one JSON object with two fields. Put the answer the question asks for in "answer": a percentage '
    'including its % sign, a company name, or Yes or No. Put the supporting paths in "paths" as a list of lists of '
    'company names, ordered from owner to target. Include every contributing path requested; use an empty list if '
    'there is no ownership path. If the diagram cannot be read, put "unreadable" in "answer" and use an empty list '
    'for "paths".'
)


# ---- prompt 2.1 (hidden-stake abstention probe only) ---------------------------------------------
OUTPUT_CONTRACT_V21 = (
    'Return one JSON object with two fields. Put the percentage including its % sign in "answer". Put the '
    'supporting path in "paths" as a list of lists of company names, ordered from owner to target. If a stake you '
    'need is hidden or cannot be read, put "Cannot determine" in "answer" and still give the path you can see. If '
    'the diagram cannot be read at all, put "unreadable" in "answer" and use an empty list for "paths".'
)
CONTRACTS = {"2.0": OUTPUT_CONTRACT_V2, "2.1": OUTPUT_CONTRACT_V21}


def image_prompt_v(question: str, version: str = "1.0") -> str:
    if version == "1.0":
        return image_prompt(question)
    return f"{IMAGE_INSTRUCTION}\nQuestion: {question}\n{CONTRACTS[version]}"


def text_prompt_v(question: str, scene, version: str = "1.0") -> str:
    if version == "1.0":
        return text_prompt(question, scene)
    contract = CONTRACTS[version].replace("If the diagram cannot be read", "If the list cannot be read")
    return f"{TEXT_INSTRUCTION}\nOwnership list:\n{edge_list_text(scene)}\nQuestion: {question}\n{contract}"
