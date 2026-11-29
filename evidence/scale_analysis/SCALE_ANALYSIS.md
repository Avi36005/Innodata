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
