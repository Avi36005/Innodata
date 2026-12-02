"""Every version string that can change a frozen artifact lives here.

Bump rules (see docs/DESIGN.md section 5):
- SCHEMA_VERSION: fields of the scene / task records change.
- GENERATOR_VERSION: any change that can alter which graph a seed produces.
- RENDERER_VERSION: any change that can alter pixels of a PNG.
- PROMPT_VERSION: any change to the model-facing text.
- PARSER_VERSION: any change to how replies are parsed or graded.
A change to any of the last four creates a new benchmark version; frozen run evidence keeps
the versions it was produced with.
"""

SCHEMA_VERSION = "1.0"
GENERATOR_VERSION = "1.0"
RENDERER_VERSION = "1.0"
PROMPT_VERSION = "1.0"
PARSER_VERSION = "1.4"  # 1.1: legal-name normalization; 1.2: Yes/No answers, no-path items, Indian legal forms; 1.3: "Cannot determine" for hidden-stake items (no effect on earlier grades); 1.4: one leading <thought> reasoning block removed (changes only Gemma 4 grades)
BENCHMARK_VERSION = "ps2-ownership-1.0"

VERSIONS = {
    "benchmark": BENCHMARK_VERSION,
    "schema": SCHEMA_VERSION,
    "generator": GENERATOR_VERSION,
    "renderer": RENDERER_VERSION,
    "prompt": PROMPT_VERSION,
    "parser": PARSER_VERSION,
}

# Benchmark v2 (difficulty levels 1-2). Level 0 is benchmark v1 above and stays frozen.
BENCHMARK2_VERSION = "ps2-ownership-2.2"
GENERATOR2_VERSION = "2.0"
RENDERER2_VERSION = "2.2"  # 2.1: min jog 24 px; 2.2: exact-vertical rewired routes, exact route-through-box check (2.1 data rebuilt before any model run)
VERSIONS_V2 = {"benchmark": BENCHMARK2_VERSION, "schema": SCHEMA_VERSION, "generator": GENERATOR2_VERSION,
               "renderer": RENDERER2_VERSION, "prompt": PROMPT_VERSION, "parser": PARSER_VERSION}
