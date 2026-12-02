# Scale analysis (recomputed from scores.jsonl)

Percentages are `k/n` with Wilson 95% intervals. A *pair* is an original chart and its one-arrow change; it counts only if the answer AND the path are right on both. The bootstrap interval resamples cases. McNemar compares, within the same pairs, how often only the original or only the changed chart was right.

## ollama/gemma3n:e4b · `scale-v1` · run `gemma-scale-v1`

- **Pairs right on both images: 0.2% (1/500; 0.0–1.1)**; bootstrap 95% {'lo': 0.0, 'hi': 0.6}
- Items: answer 3.1% (31/1000; 2.2–4.4); path 29.6% (296/1000; 26.9–32.5); both 2.3% (23/1000; 1.5–3.4)
- Answer moved when the arrow moved: 70.1% (349/498; 65.9–73.9)
- Redraw kept the same answer: 14.4% (71/494; 11.6–17.7)
- Only original right: 9 · only changed right: 12 · exact McNemar p = 0.663624
- Failure categories: {'both_wrong': 694, 'evidence_only': 273, 'answer_only': 8, 'unreadable': 1, 'malformed_json': 1}
- Strict-format check: 60 answers lacked a % sign, of which 1 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 77.2% (258/334; 72.5–81.4)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 3.9% (13/334; 2.3–6.5) | 0.6% (1/167; 0.1–3.3) |
| single_path | 3.0% (10/334; 1.6–5.4) | 0.0% (0/167; 0–2.2) |
| two_path_total | 0.0% (0/332; 0.0–1.1) | 0.0% (0/166; 0.0–2.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 2.3% (23/1000; 1.5–3.4) | 0.2% (1/500; 0.0–1.1) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 4-6 | 2.9% (21/716; 1.9–4.4) | 0.0% (0/358; 0.0–1.1) |
| 7-9 | 0.7% (2/284; 0.2–2.5) | 0.7% (1/142; 0.1–3.9) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 8-11 | 0.0% (0/26; 0–12.9) | 0.0% (0/13; 0–22.8) |
| ≤7 | 2.4% (23/974; 1.6–3.5) | 0.2% (1/487; 0.0–1.2) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 0 | 2.3% (23/1000; 1.5–3.4) | 0.2% (1/500; 0.0–1.1) |

## ollama/gemma3n:e4b · `scale-v2-L1` · run `gemma-scale-v2-L1`

- **Pairs right on both images: 0.0% (0/500; 0–0.8)**; bootstrap 95% {'lo': 0.0, 'hi': 0.0}
- Items: answer 0.3% (3/1000; 0.1–0.9); path 7.0% (70/1000; 5.6–8.8); both 0.2% (2/1000; 0.1–0.7)
- Answer moved when the arrow moved: 26.3% (131/498; 22.6–30.3)
- Redraw kept the same answer: 24.9% (124/497; 21.3–28.9)
- Only original right: 2 · only changed right: 0 · exact McNemar p = 0.5
- Failure categories: {'both_wrong': 927, 'evidence_only': 68, 'unreadable': 1, 'malformed_json': 1, 'answer_only': 1}
- Strict-format check: 113 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 89.5% (299/334; 85.8–92.4)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 0.6% (2/334; 0.2–2.2) | 0.0% (0/167; 0–2.2) |
| single_path | 0.0% (0/334; 0–1.1) | 0.0% (0/167; 0–2.2) |
| two_path_total | 0.0% (0/332; 0.0–1.1) | 0.0% (0/166; 0.0–2.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 0.4% (2/460; 0.1–1.6) | 0.0% (0/230; 0–1.6) |
| 3 | 0.0% (0/422; 0–0.9) | 0.0% (0/211; 0–1.8) |
| 4 | 0.0% (0/118; 0–3.2) | 0.0% (0/59; 0–6.1) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 0.2% (1/560; 0.0–1.0) | 0.0% (0/280; 0–1.4) |
| 13+ | 0.0% (0/230; 0–1.6) | 0.0% (0/115; 0–3.2) |
| 7-9 | 0.5% (1/210; 0.1–2.6) | 0.0% (0/105; 0–3.5) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 0.0% (0/396; 0–1.0) | 0.0% (0/198; 0–1.9) |
| 16+ | 0.0% (0/10; 0–27.8) | 0.0% (0/5; 0–43.4) |
| 8-11 | 0.3% (2/594; 0.1–1.2) | 0.0% (0/297; 0–1.3) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 1 | 0.0% (0/8; 0–32.4) | 0.0% (0/4; 0–49.0) |
| 2 | 0.9% (1/106; 0.2–5.2) | 0.0% (0/53; 0–6.8) |
| 3+ | 0.1% (1/886; 0.0–0.6) | 0.0% (0/443; 0–0.9) |

## ollama/gemma3n:e4b · `scale-v2-L2` · run `gemma-scale-v2-L2`

- **Pairs right on both images: 0.0% (0/363; 0–1.0)**; bootstrap 95% {'lo': 0.0, 'hi': 0.0}
- Items: answer 0.0% (0/727; 0.0–0.5); path 5.6% (41/727; 4.2–7.6); both 0.0% (0/727; 0.0–0.5)
- Answer moved when the arrow moved: 39.9% (144/361; 35.0–45.0)
- Redraw kept the same answer: 25.9% (94/363; 21.7–30.6)
- Only original right: 0 · only changed right: 0 · exact McNemar p = 1.0
- Failure categories: {'both_wrong': 684, 'evidence_only': 41, 'malformed_json': 2}
- Strict-format check: 40 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 78.6% (191/243; 73.0–83.3)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 0.0% (0/243; 0–1.6) | 0.0% (0/121; 0–3.1) |
| single_path | 0.0% (0/242; 0–1.6) | 0.0% (0/121; 0–3.1) |
| two_path_total | 0.0% (0/242; 0–1.6) | 0.0% (0/121; 0–3.1) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 0.0% (0/345; 0–1.1) | 0.0% (0/172; 0–2.2) |
| 3 | 0.0% (0/290; 0–1.3) | 0.0% (0/145; 0–2.6) |
| 4 | 0.0% (0/92; 0–4.0) | 0.0% (0/46; 0–7.7) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 0.0% (0/379; 0.0–1.0) | 0.0% (0/189; 0–2.0) |
| 13+ | 0.0% (0/136; 0–2.7) | 0.0% (0/68; 0–5.3) |
| 7-9 | 0.0% (0/212; 0–1.8) | 0.0% (0/106; 0–3.5) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 0.0% (0/257; 0–1.5) | 0.0% (0/128; 0–2.9) |
| 16+ | 0.0% (0/4; 0–49.0) | 0.0% (0/2; 0–65.8) |
| 8-11 | 0.0% (0/466; 0–0.8) | 0.0% (0/233; 0–1.6) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 1 | 0.0% (0/10; 0–27.8) | 0.0% (0/5; 0–43.4) |
| 2 | 0.0% (0/82; 0–4.5) | 0.0% (0/41; 0–8.6) |
| 3+ | 0.0% (0/635; 0–0.6) | 0.0% (0/317; 0–1.2) |

## minimaxai/minimax-m3.1-flash · `scale-v1` · run `nv-minimax-scale-v1`

- **Pairs right on both images: 100.0% (50/50; 92.9–100)**; bootstrap 95% {'lo': 100.0, 'hi': 100.0}
- Items: answer 100.0% (100/100; 96.3–100.0); path 100.0% (100/100; 96.3–100.0); both 100.0% (100/100; 96.3–100.0)
- Answer moved when the arrow moved: 100.0% (50/50; 92.9–100)
- Redraw kept the same answer: 100.0% (50/50; 92.9–100)
- Only original right: 0 · only changed right: 0 · exact McNemar p = 1.0
- Failure categories: {}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 100.0% (34/34; 89.8–100) | 100.0% (17/17; 81.6–100) |
| single_path | 100.0% (34/34; 89.8–100) | 100.0% (17/17; 81.6–100) |
| two_path_total | 100.0% (32/32; 89.3–100) | 100.0% (16/16; 80.6–100) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 100.0% (100/100; 96.3–100.0) | 100.0% (50/50; 92.9–100) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 4-6 | 100.0% (70/70; 94.8–100.0) | 100.0% (35/35; 90.1–100) |
| 7-9 | 100.0% (30/30; 88.6–100) | 100.0% (15/15; 79.6–100) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 8-11 | 100.0% (4/4; 51.0–100) | 100.0% (2/2; 34.2–100) |
| ≤7 | 100.0% (96/96; 96.2–100) | 100.0% (48/48; 92.6–100.0) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 0 | 100.0% (100/100; 96.3–100.0) | 100.0% (50/50; 92.9–100) |

## minimaxai/minimax-m3.1-flash · `scale-v2-L1` · run `nv-minimax-scale-v2-L1`

- **Pairs right on both images: 38.0% (19/50; 25.9–51.8)**; bootstrap 95% {'lo': 26.0, 'hi': 52.0}
- Items: answer 57.0% (57/100; 47.2–66.3); path 61.0% (61/100; 51.2–70.0); both 57.0% (57/100; 47.2–66.3)
- Answer moved when the arrow moved: 80.0% (24/30; 62.7–90.5)
- Redraw kept the same answer: 68.8% (22/32; 51.4–82.0)
- Only original right: 12 · only changed right: 7 · exact McNemar p = 0.359283
- Failure categories: {'empty': 24, 'both_wrong': 15, 'evidence_only': 4}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 73.5% (25/34; 56.9–85.4) | 47.1% (8/17; 26.2–69.0) |
| single_path | 55.9% (19/34; 39.5–71.1) | 41.2% (7/17; 21.6–64.0) |
| two_path_total | 40.6% (13/32; 25.5–57.7) | 25.0% (4/16; 10.2–49.5) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 71.4% (30/42; 56.4–82.8) | 47.6% (10/21; 28.3–67.6) |
| 3 | 43.2% (19/44; 29.7–57.8) | 27.3% (6/22; 13.2–48.2) |
| 4 | 57.1% (8/14; 32.6–78.6) | 42.9% (3/7; 15.8–75.0) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 61.7% (37/60; 49.0–72.9) | 43.3% (13/30; 27.4–60.8) |
| 13+ | 38.5% (10/26; 22.4–57.5) | 15.4% (2/13; 4.3–42.2) |
| 7-9 | 71.4% (10/14; 45.4–88.3) | 57.1% (4/7; 25.0–84.2) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 42.5% (17/40; 28.5–57.8) | 25.0% (5/20; 11.2–46.9) |
| 8-11 | 66.7% (40/60; 54.1–77.3) | 46.7% (14/30; 30.2–63.9) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 1 | 50.0% (1/2; 9.5–90.5) | 0.0% (0/1; 0–79.3) |
| 2 | 56.2% (9/16; 33.2–76.9) | 50.0% (4/8; 21.5–78.5) |
| 3+ | 57.3% (47/82; 46.5–67.5) | 36.6% (15/41; 23.6–51.9) |

## minimaxai/minimax-m3.1-flash · `scale-v2-L2` · run `nv-minimax-scale-v2-L2`

- **Pairs right on both images: 26.0% (13/50; 15.9–39.6)**; bootstrap 95% {'lo': 14.0, 'hi': 38.0}
- Items: answer 53.0% (53/100; 43.3–62.5); path 51.0% (51/100; 41.3–60.6); both 49.0% (49/100; 39.4–58.7)
- Answer moved when the arrow moved: 80.0% (20/25; 60.9–91.1)
- Redraw kept the same answer: 65.4% (17/26; 46.2–80.6)
- Only original right: 14 · only changed right: 9 · exact McNemar p = 0.404873
- Failure categories: {'empty': 31, 'both_wrong': 14, 'answer_only': 4, 'evidence_only': 2}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 61.8% (21/34; 45.0–76.1) | 29.4% (5/17; 13.3–53.1) |
| single_path | 61.8% (21/34; 45.0–76.1) | 41.2% (7/17; 21.6–64.0) |
| two_path_total | 21.9% (7/32; 11.0–38.8) | 6.2% (1/16; 1.1–28.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 58.7% (27/46; 44.3–71.7) | 30.4% (7/23; 15.6–50.9) |
| 3 | 38.1% (16/42; 25.0–53.2) | 23.8% (5/21; 10.6–45.1) |
| 4 | 50.0% (6/12; 25.4–74.6) | 16.7% (1/6; 3.0–56.4) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 53.8% (28/52; 40.5–66.7) | 34.6% (9/26; 19.4–53.8) |
| 13+ | 38.5% (10/26; 22.4–57.5) | 7.7% (1/13; 1.4–33.3) |
| 7-9 | 50.0% (11/22; 30.7–69.3) | 27.3% (3/11; 9.7–56.6) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 40.5% (17/42; 27.0–55.5) | 14.3% (3/21; 5.0–34.6) |
| 8-11 | 55.2% (32/58; 42.5–67.3) | 34.5% (10/29; 19.9–52.7) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 83.3% (5/6; 43.6–97.0) | 66.7% (2/3; 20.8–93.9) |
| 3+ | 46.8% (44/94; 37.0–56.8) | 23.4% (11/47; 13.6–37.2) |

## minimaxai/minimax-m3.1-flash · `scale-v3-L3` · run `nv-minimax-scale-v3-L3`

- **Pairs right on both images: 22.0% (11/50; 12.8–35.2)**; bootstrap 95% {'lo': 12.0, 'hi': 34.0}
- Items: answer 42.0% (42/100; 32.8–51.8); path 46.0% (46/100; 36.6–55.7); both 41.0% (41/100; 31.9–50.8)
- Answer moved when the arrow moved: 84.0% (21/25; 65.3–93.6)
- Redraw kept the same answer: 48.1% (13/27; 30.7–66.0)
- Only original right: 9 · only changed right: 10 · exact McNemar p = 1.0
- Failure categories: {'empty': 29, 'both_wrong': 24, 'evidence_only': 5, 'answer_only': 1}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 61.8% (21/34; 45.0–76.1) | 41.2% (7/17; 21.6–64.0) |
| single_path | 41.2% (14/34; 26.4–57.8) | 17.6% (3/17; 6.2–41.0) |
| two_path_total | 18.8% (6/32; 8.9–35.3) | 6.2% (1/16; 1.1–28.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 54.2% (26/48; 40.3–67.4) | 33.3% (8/24; 18.0–53.3) |
| 3 | 26.5% (9/34; 14.6–43.1) | 17.6% (3/17; 6.2–41.0) |
| 4 | 33.3% (6/18; 16.3–56.3) | 0.0% (0/9; 0–29.9) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 36.0% (18/50; 24.1–49.9) | 16.0% (4/25; 6.4–34.7) |
| 13+ | 25.0% (5/20; 11.2–46.9) | 10.0% (1/10; 1.8–40.4) |
| 7-9 | 60.0% (18/30; 42.3–75.4) | 40.0% (6/15; 19.8–64.3) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 20.6% (7/34; 10.3–36.8) | 5.9% (1/17; 1.0–27.0) |
| 8-11 | 51.5% (34/66; 39.7–63.2) | 30.3% (10/33; 17.4–47.3) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 45.0% (9/20; 25.8–65.8) | 20.0% (2/10; 5.7–51.0) |
| 3+ | 40.0% (32/80; 30.0–51.0) | 22.5% (9/40; 12.3–37.5) |

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · `scale-v1` · run `nv-nanoOmni-scale-v1`

- **Pairs right on both images: 38.0% (19/50; 25.9–51.8)**; bootstrap 95% {'lo': 24.0, 'hi': 52.0}
- Items: answer 59.0% (59/100; 49.2–68.1); path 60.0% (60/100; 50.2–69.1); both 56.0% (56/100; 46.2–65.3)
- Answer moved when the arrow moved: 100.0% (37/37; 90.6–100)
- Redraw kept the same answer: 60.5% (23/38; 44.7–74.4)
- Only original right: 10 · only changed right: 8 · exact McNemar p = 0.814529
- Failure categories: {'both_wrong': 23, 'empty': 14, 'evidence_only': 4, 'answer_only': 3}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 11.8% (4/34; 4.7–26.6)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 67.6% (23/34; 50.8–80.9) | 47.1% (8/17; 26.2–69.0) |
| single_path | 61.8% (21/34; 45.0–76.1) | 47.1% (8/17; 26.2–69.0) |
| two_path_total | 37.5% (12/32; 22.9–54.7) | 18.8% (3/16; 6.6–43.0) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 56.0% (56/100; 46.2–65.3) | 38.0% (19/50; 25.9–51.8) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 4-6 | 60.0% (42/70; 48.3–70.7) | 45.7% (16/35; 30.5–61.8) |
| 7-9 | 46.7% (14/30; 30.2–63.9) | 20.0% (3/15; 7.0–45.2) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 8-11 | 25.0% (1/4; 4.6–69.9) | 0.0% (0/2; 0–65.8) |
| ≤7 | 57.3% (55/96; 47.3–66.7) | 39.6% (19/48; 27.0–53.7) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 0 | 56.0% (56/100; 46.2–65.3) | 38.0% (19/50; 25.9–51.8) |

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · `scale-v2-L1` · run `nv-nanoOmni-scale-v2-L1`

- **Pairs right on both images: 10.0% (5/50; 4.3–21.4)**; bootstrap 95% {'lo': 2.0, 'hi': 20.0}
- Items: answer 25.0% (25/100; 17.5–34.3); path 28.0% (28/100; 20.1–37.5); both 25.0% (25/100; 17.5–34.3)
- Answer moved when the arrow moved: 93.8% (15/16; 71.7–98.9)
- Redraw kept the same answer: 23.8% (5/21; 10.6–45.1)
- Only original right: 10 · only changed right: 5 · exact McNemar p = 0.301758
- Failure categories: {'empty': 45, 'both_wrong': 26, 'evidence_only': 3, 'malformed_json': 1}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 5.9% (2/34; 1.6–19.1)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 32.4% (11/34; 19.1–49.2) | 11.8% (2/17; 3.3–34.3) |
| single_path | 26.5% (9/34; 14.6–43.1) | 11.8% (2/17; 3.3–34.3) |
| two_path_total | 15.6% (5/32; 6.9–31.8) | 6.2% (1/16; 1.1–28.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 31.0% (13/42; 19.1–46.0) | 14.3% (3/21; 5.0–34.6) |
| 3 | 9.1% (4/44; 3.6–21.2) | 0.0% (0/22; 0.0–14.9) |
| 4 | 57.1% (8/14; 32.6–78.6) | 28.6% (2/7; 8.2–64.1) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 31.7% (19/60; 21.3–44.2) | 16.7% (5/30; 7.3–33.6) |
| 13+ | 7.7% (2/26; 2.1–24.1) | 0.0% (0/13; 0–22.8) |
| 7-9 | 28.6% (4/14; 11.7–54.6) | 0.0% (0/7; 0–35.4) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 10.0% (4/40; 4.0–23.1) | 0.0% (0/20; 0–16.1) |
| 8-11 | 35.0% (21/60; 24.2–47.6) | 16.7% (5/30; 7.3–33.6) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 1 | 50.0% (1/2; 9.5–90.5) | 0.0% (0/1; 0–79.3) |
| 2 | 18.8% (3/16; 6.6–43.0) | 0.0% (0/8; 0–32.4) |
| 3+ | 25.6% (21/82; 17.4–36.0) | 12.2% (5/41; 5.3–25.5) |

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · `scale-v2-L2` · run `nv-nanoOmni-scale-v2-L2`

- **Pairs right on both images: 12.0% (6/50; 5.6–23.8)**; bootstrap 95% {'lo': 4.0, 'hi': 22.0}
- Items: answer 25.0% (25/100; 17.5–34.3); path 28.0% (28/100; 20.1–37.5); both 23.0% (23/100; 15.8–32.2)
- Answer moved when the arrow moved: 82.6% (19/23; 62.9–93.0)
- Redraw kept the same answer: 43.5% (10/23; 25.6–63.2)
- Only original right: 10 · only changed right: 1 · exact McNemar p = 0.011719
- Failure categories: {'empty': 39, 'both_wrong': 31, 'evidence_only': 5, 'answer_only': 2}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 11.8% (4/34; 4.7–26.6)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 26.5% (9/34; 14.6–43.1) | 11.8% (2/17; 3.3–34.3) |
| single_path | 32.4% (11/34; 19.1–49.2) | 17.6% (3/17; 6.2–41.0) |
| two_path_total | 9.4% (3/32; 3.2–24.2) | 6.2% (1/16; 1.1–28.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 23.9% (11/46; 13.9–37.9) | 8.7% (2/23; 2.4–26.8) |
| 3 | 16.7% (7/42; 8.3–30.6) | 9.5% (2/21; 2.7–28.9) |
| 4 | 41.7% (5/12; 19.3–68.0) | 33.3% (2/6; 9.7–70.0) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 32.7% (17/52; 21.5–46.2) | 19.2% (5/26; 8.5–37.9) |
| 13+ | 7.7% (2/26; 2.1–24.1) | 0.0% (0/13; 0–22.8) |
| 7-9 | 18.2% (4/22; 7.3–38.5) | 9.1% (1/11; 1.6–37.7) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 11.9% (5/42; 5.2–25.0) | 4.8% (1/21; 0.8–22.7) |
| 8-11 | 31.0% (18/58; 20.6–43.8) | 17.2% (5/29; 7.6–34.5) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 66.7% (4/6; 30.0–90.3) | 66.7% (2/3; 20.8–93.9) |
| 3+ | 20.2% (19/94; 13.3–29.4) | 8.5% (4/47; 3.4–19.9) |

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · `scale-v3-L3` · run `nv-nanoOmni-scale-v3-L3`

- **Pairs right on both images: 6.0% (3/50; 2.1–16.2)**; bootstrap 95% {'lo': 0.0, 'hi': 14.0}
- Items: answer 19.0% (19/100; 12.5–27.8); path 21.0% (21/100; 14.2–30.0); both 18.0% (18/100; 11.7–26.7)
- Answer moved when the arrow moved: 92.3% (24/26; 75.9–97.9)
- Redraw kept the same answer: 31.8% (7/22; 16.4–52.7)
- Only original right: 7 · only changed right: 5 · exact McNemar p = 0.774414
- Failure categories: {'both_wrong': 44, 'empty': 34, 'evidence_only': 3, 'answer_only': 1}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 14.7% (5/34; 6.4–30.1)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 32.4% (11/34; 19.1–49.2) | 17.6% (3/17; 6.2–41.0) |
| single_path | 11.8% (4/34; 4.7–26.6) | 0.0% (0/17; 0–18.4) |
| two_path_total | 9.4% (3/32; 3.2–24.2) | 0.0% (0/16; 0–19.4) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 22.9% (11/48; 13.3–36.5) | 12.5% (3/24; 4.3–31.0) |
| 3 | 14.7% (5/34; 6.4–30.1) | 0.0% (0/17; 0–18.4) |
| 4 | 11.1% (2/18; 3.1–32.8) | 0.0% (0/9; 0–29.9) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 18.0% (9/50; 9.8–30.8) | 8.0% (2/25; 2.2–25.0) |
| 13+ | 5.0% (1/20; 0.9–23.6) | 0.0% (0/10; 0–27.8) |
| 7-9 | 26.7% (8/30; 14.2–44.4) | 6.7% (1/15; 1.2–29.8) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 2.9% (1/34; 0.5–14.9) | 0.0% (0/17; 0–18.4) |
| 8-11 | 25.8% (17/66; 16.7–37.4) | 9.1% (3/33; 3.1–23.6) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 20.0% (4/20; 8.1–41.6) | 0.0% (0/10; 0–27.8) |
| 3+ | 17.5% (14/80; 10.7–27.3) | 7.5% (3/40; 2.6–19.9) |

## nvidia/nemotron-3.5-super-vl-120b-a12b · `scale-v1` · run `nv-superVL-scale-v1`

- **Pairs right on both images: 66.0% (33/50; 52.2–77.6)**; bootstrap 95% {'lo': 52.0, 'hi': 78.0}
- Items: answer 77.0% (77/100; 67.8–84.2); path 79.0% (79/100; 70.0–85.8); both 77.0% (77/100; 67.8–84.2)
- Answer moved when the arrow moved: 100.0% (44/44; 92.0–100.0)
- Redraw kept the same answer: 73.3% (33/45; 59.0–84.0)
- Only original right: 4 · only changed right: 7 · exact McNemar p = 0.548828
- Failure categories: {'both_wrong': 14, 'empty': 7, 'evidence_only': 2}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 88.2% (30/34; 73.4–95.3) | 76.5% (13/17; 52.7–90.4) |
| single_path | 73.5% (25/34; 56.9–85.4) | 64.7% (11/17; 41.3–82.7) |
| two_path_total | 68.8% (22/32; 51.4–82.0) | 56.2% (9/16; 33.2–76.9) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 77.0% (77/100; 67.8–84.2) | 66.0% (33/50; 52.2–77.6) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 4-6 | 81.4% (57/70; 70.8–88.8) | 74.3% (26/35; 57.9–85.8) |
| 7-9 | 66.7% (20/30; 48.8–80.8) | 46.7% (7/15; 24.8–69.9) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 8-11 | 25.0% (1/4; 4.6–69.9) | 0.0% (0/2; 0–65.8) |
| ≤7 | 79.2% (76/96; 70.0–86.1) | 68.8% (33/48; 54.7–80.1) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 0 | 77.0% (77/100; 67.8–84.2) | 66.0% (33/50; 52.2–77.6) |

## nvidia/nemotron-3.5-super-vl-120b-a12b · `scale-v2-L1` · run `nv-superVL-scale-v2-L1`

- **Pairs right on both images: 18.0% (9/50; 9.8–30.8)**; bootstrap 95% {'lo': 8.0, 'hi': 30.0}
- Items: answer 47.0% (47/100; 37.5–56.7); path 49.0% (49/100; 39.4–58.7); both 47.0% (47/100; 37.5–56.7)
- Answer moved when the arrow moved: 48.7% (19/39; 33.9–63.8)
- Redraw kept the same answer: 48.6% (18/37; 33.4–64.1)
- Only original right: 18 · only changed right: 11 · exact McNemar p = 0.264931
- Failure categories: {'both_wrong': 39, 'empty': 12, 'evidence_only': 2}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 2.9% (1/34; 0.5–14.9)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 64.7% (22/34; 47.9–78.5) | 29.4% (5/17; 13.3–53.1) |
| single_path | 44.1% (15/34; 28.9–60.5) | 11.8% (2/17; 3.3–34.3) |
| two_path_total | 31.2% (10/32; 18.0–48.6) | 12.5% (2/16; 3.5–36.0) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 61.9% (26/42; 46.8–75.0) | 23.8% (5/21; 10.6–45.1) |
| 3 | 29.5% (13/44; 18.2–44.2) | 9.1% (2/22; 2.5–27.8) |
| 4 | 57.1% (8/14; 32.6–78.6) | 28.6% (2/7; 8.2–64.1) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 46.7% (28/60; 34.6–59.1) | 16.7% (5/30; 7.3–33.6) |
| 13+ | 38.5% (10/26; 22.4–57.5) | 7.7% (1/13; 1.4–33.3) |
| 7-9 | 64.3% (9/14; 38.8–83.7) | 42.9% (3/7; 15.8–75.0) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 35.0% (14/40; 22.1–50.5) | 10.0% (2/20; 2.8–30.1) |
| 8-11 | 55.0% (33/60; 42.5–66.9) | 23.3% (7/30; 11.8–40.9) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 1 | 50.0% (1/2; 9.5–90.5) | 0.0% (0/1; 0–79.3) |
| 2 | 43.8% (7/16; 23.1–66.8) | 25.0% (2/8; 7.1–59.1) |
| 3+ | 47.6% (39/82; 37.1–58.2) | 17.1% (7/41; 8.5–31.3) |

## nvidia/nemotron-3.5-super-vl-120b-a12b · `scale-v2-L2` · run `nv-superVL-scale-v2-L2`

- **Pairs right on both images: 16.0% (8/50; 8.3–28.5)**; bootstrap 95% {'lo': 6.0, 'hi': 26.0}
- Items: answer 38.0% (38/100; 29.1–47.8); path 41.0% (41/100; 31.9–50.8); both 38.0% (38/100; 29.1–47.8)
- Answer moved when the arrow moved: 45.9% (17/37; 31.0–61.6)
- Redraw kept the same answer: 44.7% (17/38; 30.1–60.3)
- Only original right: 16 · only changed right: 6 · exact McNemar p = 0.052479
- Failure categories: {'both_wrong': 42, 'empty': 17, 'evidence_only': 3}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 47.1% (16/34; 31.5–63.3) | 17.6% (3/17; 6.2–41.0) |
| single_path | 55.9% (19/34; 39.5–71.1) | 29.4% (5/17; 13.3–53.1) |
| two_path_total | 9.4% (3/32; 3.2–24.2) | 0.0% (0/16; 0–19.4) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 41.3% (19/46; 28.3–55.7) | 13.0% (3/23; 4.5–32.1) |
| 3 | 23.8% (10/42; 13.5–38.5) | 9.5% (2/21; 2.7–28.9) |
| 4 | 75.0% (9/12; 46.8–91.1) | 50.0% (3/6; 18.8–81.2) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 44.2% (23/52; 31.6–57.7) | 23.1% (6/26; 11.0–42.1) |
| 13+ | 15.4% (4/26; 6.1–33.5) | 0.0% (0/13; 0–22.8) |
| 7-9 | 50.0% (11/22; 30.7–69.3) | 18.2% (2/11; 5.1–47.7) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 26.2% (11/42; 15.3–41.1) | 9.5% (2/21; 2.7–28.9) |
| 8-11 | 46.6% (27/58; 34.3–59.2) | 20.7% (6/29; 9.8–38.4) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 66.7% (4/6; 30.0–90.3) | 66.7% (2/3; 20.8–93.9) |
| 3+ | 36.2% (34/94; 27.2–46.2) | 12.8% (6/47; 6.0–25.2) |

## nvidia/nemotron-3.5-super-vl-120b-a12b · `scale-v3-L3` · run `nv-superVL-scale-v3-L3`

- **Pairs right on both images: 12.0% (6/50; 5.6–23.8)**; bootstrap 95% {'lo': 4.0, 'hi': 22.0}
- Items: answer 34.0% (34/100; 25.5–43.7); path 38.0% (38/100; 29.1–47.8); both 34.0% (34/100; 25.5–43.7)
- Answer moved when the arrow moved: 57.9% (22/38; 42.2–72.1)
- Redraw kept the same answer: 40.0% (12/30; 24.6–57.7)
- Only original right: 9 · only changed right: 13 · exact McNemar p = 0.523467
- Failure categories: {'both_wrong': 46, 'empty': 16, 'evidence_only': 4}
- Strict-format check: 0 answers lacked a % sign, of which 0 were numerically right (the cost of strict format). Name questions answered with a number instead of a company: 0.0% (0/34; 0–10.2)

**By family**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| intermediary | 52.9% (18/34; 36.7–68.5) | 23.5% (4/17; 9.6–47.3) |
| single_path | 32.4% (11/34; 19.1–49.2) | 5.9% (1/17; 1.0–27.0) |
| two_path_total | 15.6% (5/32; 6.9–31.8) | 6.2% (1/16; 1.1–28.3) |

**By hops (longest reference path)**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 45.8% (22/48; 32.6–59.7) | 16.7% (4/24; 6.7–35.9) |
| 3 | 20.6% (7/34; 10.3–36.8) | 5.9% (1/17; 1.0–27.0) |
| 4 | 27.8% (5/18; 12.5–50.9) | 11.1% (1/9; 2.0–43.5) |

**By companies on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 10-12 | 32.0% (16/50; 20.8–45.8) | 12.0% (3/25; 4.2–30.0) |
| 13+ | 20.0% (4/20; 8.1–41.6) | 0.0% (0/10; 0–27.8) |
| 7-9 | 46.7% (14/30; 30.2–63.9) | 20.0% (3/15; 7.0–45.2) |

**By arrows on chart**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 12-15 | 11.8% (4/34; 4.7–26.6) | 0.0% (0/17; 0–18.4) |
| 8-11 | 45.5% (30/66; 34.0–57.4) | 18.2% (6/33; 8.6–34.4) |

**By traps**

| Bucket | Items: answer and path right | Pairs right on both |
|---|---|---|
| 2 | 30.0% (6/20; 14.5–51.9) | 0.0% (0/10; 0–27.8) |
| 3+ | 35.0% (28/80; 25.5–45.9) | 15.0% (6/40; 7.1–29.1) |
