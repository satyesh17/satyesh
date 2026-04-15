# LLM Inference Parameter Evaluation — AWS Bedrock (Claude Opus 4.5)

Hands-on evaluation of how **temperature**, **top_p**, and **top_k** inference parameters affect the outputs of `claude-opus-4-5` via the **AWS Bedrock Converse API** using `boto3`.

---

## Overview

This project explores how different sampling parameters influence LLM response quality, verbosity, and variability. Two Python scripts were written to systematically test parameter combinations, and the raw outputs are captured in `.log` files for analysis.

| Script | Parameters Tested | Test Cases |
|---|---|---|
| `boto3_bedrock_top_K.py` | `temperature` + `top_k`, `topP` + `top_k` | 4 |
| `boto3_bedrock_top_P.py` | `temperature` (5 values), `topP` (5 values) | 10 |

**Model used:** `us.anthropic.claude-opus-4-5-20251101-v1:0`  
**API:** AWS Bedrock Converse API  
**Test prompt:** `"Tell me one paragraph about Badminton"`

---

## Repository Structure

```
.
├── boto3_bedrock_top_K.py       # Script testing top_k paired with temperature & top_p
├── boto3_bedrock_top_P.py       # Script testing temperature and top_p independently
├── Top-K based output.log       # Raw output log from the top_k script
├── Top-P based output.log       # Raw output log from the top_p script
└── README.md                    # This file
```

---

## Prerequisites

- Python 3.8+
- AWS account with Bedrock access enabled for `claude-opus-4-5`
- AWS credentials configured (`~/.aws/credentials` or environment variables)
- `boto3` installed

```bash
pip install boto3
```

---

## How to Run

**Test 1 — Top-K evaluation (4 test cases)**
```bash
python3 boto3_bedrock_top_K.py
```
Enter your prompt when prompted. The script runs 4 configurations combining `temperature` and `topP` each paired with different `top_k` values.

**Test 2 — Top-P evaluation (10 test cases)**
```bash
python3 boto3_bedrock_top_P.py
```
Enter your prompt when prompted. The script runs 5 temperature sweeps followed by 5 top_p sweeps (no top_k constraint).

Both scripts print token usage, latency, and stop reason for every test case, and display a grand total at the end.

---

## Parameter Configurations

### `boto3_bedrock_top_K.py`

| Test | Parameter | Value | top_k |
|------|-----------|-------|-------|
| 1 | temperature | 0.1 | 10 |
| 2 | temperature | 1.0 | 250 |
| 3 | topP | 0.5 | 10 |
| 4 | topP | 0.99 | 250 |

### `boto3_bedrock_top_P.py`

| Test | Parameter | Value |
|------|-----------|-------|
| 1 | temperature | 0.1 |
| 2 | temperature | 0.3 |
| 3 | temperature | 0.5 |
| 4 | temperature | 0.9 |
| 5 | temperature | 1.0 |
| 6 | topP | 0.1 |
| 7 | topP | 0.3 |
| 8 | topP | 0.5 |
| 9 | topP | 0.8 |
| 10 | topP | 0.99 |

---

## Results Summary

### Output Token Counts (Top-K Script)

| Test | Config | Output Tokens |
|------|--------|--------------|
| 1 | temp=0.1, top_k=10 | 151 |
| 2 | temp=1.0, top_k=250 | 154 |
| 3 | topP=0.5, top_k=10 | 173 |
| 4 | topP=0.99, top_k=250 | 172 |

> **Temperature delta (top_k script):** 3 tokens | **top_p delta (top_k script):** 21 tokens

### Output Token Counts (Top-P Script)

**Temperature sweep:**

| Test | temp | Output Tokens |
|------|------|--------------|
| 1 | 0.1 | 159 |
| 2 | 0.3 | 151 |
| 3 | 0.5 | 194 |
| 4 | 0.9 | 168 |
| 5 | 1.0 | 183 |

**top_p sweep (no top_k):**

| Test | topP | Output Tokens |
|------|------|--------------|
| 6 | 0.1 | 173 |
| 7 | 0.3 | 151 |
| 8 | 0.5 | 149 |
| 9 | 0.8 | 173 |
| 10 | 0.99 | 165 |

---

## Key Observations

### 1. Temperature behaves similarly across the range
Sweeping temperature from 0.1 (deterministic) to 1.0 (creative) produced outputs that were structurally very similar. The core content, factual accuracy, and sentence length did not change dramatically. Minor phrasing shifts were observed at higher temperatures, but the outputs were not meaningfully more "creative" or varied than low-temperature ones.

### 2. top_p outperforms top_k in showing sampling variation
When `top_p` was used **without** the constraint of `top_k`, responses showed noticeably more lexical diversity and introduced additional context (e.g., the shuttlecock's aerodynamic properties, the Duke of Beaufort origin story, the "birdie" nickname). The `top_k` parameter, by hard-capping the candidate vocabulary, limited this variation even when paired with high `top_p` values.

### 3. top_p consistently produced more output tokens than top_k
Across comparable test cases, responses generated under pure `top_p` sampling tended to be longer (higher output token counts) than those generated with `top_k` applied. The vocabulary restriction imposed by `top_k` appears to push the model toward tighter, more compressed phrasing.

### 4. Practical guidance
- Use **low temperature (≤ 0.3)** for factual, consistent, production-grade outputs.
- Use **top_p (0.8–0.99)** without top_k when richer vocabulary and natural-sounding diversity are desired.
- **top_k** is useful for tightly controlling randomness when you want strict vocabulary pruning, but it can suppress the natural expressiveness that top_p enables.
- Avoid combining high top_p with high top_k simultaneously — the top_k ceiling can override the diversity top_p would otherwise unlock.

---

## AWS Bedrock API Notes

- `temperature` and `topP` are passed via the `inferenceConfig` dict in the `converse()` call.
- `top_k` is a model-specific parameter passed via `additionalModelRequestFields`.
- The `guardrailConfig` block is included as a comment placeholder in the top_k script — uncomment and supply your guardrail ID to enable content filtering.
- Token usage and latency are returned in `response["usage"]` and `response["metrics"]` respectively.

---

## License

MIT — feel free to use and adapt these scripts for your own LLM evaluation work.
