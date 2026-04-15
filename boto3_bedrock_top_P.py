import os
import boto3

client = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

PROMPT = input("Enter your prompt: ")

test_cases = [
    {
        "label": "Very low temperature (0.1) — highly deterministic",
        "inferenceConfig": {"maxTokens": 256, "temperature": 0.1},
    },
    {
        "label": "Low temperature (0.3) — focused & consistent",
        "inferenceConfig": {"maxTokens": 256, "temperature": 0.3},
    },
    {
        "label": "Mid temperature (0.5) — balanced",
        "inferenceConfig": {"maxTokens": 256, "temperature": 0.5},
    },
    {
        "label": "High temperature (0.9) — creative & varied",
        "inferenceConfig": {"maxTokens": 256, "temperature": 0.9},
    },
    {
        "label": "Max temperature (1.0) — most random",
        "inferenceConfig": {"maxTokens": 256, "temperature": 1.0},
    },
    {
        "label": "Very low top_p (0.1) — ultra conservative sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.1},
    },
    {
        "label": "Low top_p (0.3) — conservative sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.3},
    },
    {
        "label": "Mid top_p (0.5) — moderate sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.5},
    },
    {
        "label": "High top_p (0.8) — diverse sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.8},
    },
    {
        "label": "Max top_p (0.99) — most diverse sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.99},
    },
]

print("=" * 70)
print(f"PROMPT: {PROMPT}")
print(f"Total test cases: {len(test_cases)}")
print("=" * 70)

total_input_tokens  = 0
total_output_tokens = 0
total_tokens        = 0

for i, case in enumerate(test_cases, 1):
    param_used  = "temperature" if "temperature" in case["inferenceConfig"] else "topP"
    param_value = case["inferenceConfig"][param_used]

    print(f"\n[Test {i}/{len(test_cases)}] {case['label']}")
    print(f"  {param_used} = {param_value}")
    print("-" * 70)

    try:
        response = client.converse(
            modelId="us.anthropic.claude-opus-4-5-20251101-v1:0",
            system=[
                {"text": "You are a helpful assistant. Answer concisely."}
            ],
            messages=[
                {"role": "user", "content": [{"text": PROMPT}]}
            ],
            inferenceConfig=case["inferenceConfig"],
        )

        output  = response["output"]["message"]["content"][0]["text"]
        usage   = response["usage"]
        metrics = response.get("metrics", {})

        total_input_tokens  += usage["inputTokens"]
        total_output_tokens += usage["outputTokens"]
        total_tokens        += usage["totalTokens"]

        print(f"  Response      : {output}")
        print(f"\n  Token usage:")
        print(f"    Input tokens  : {usage['inputTokens']}")
        print(f"    Output tokens : {usage['outputTokens']}")
        print(f"    Total tokens  : {usage['totalTokens']}")
        print(f"    Latency (ms)  : {metrics.get('latencyMs', 'N/A')}")
        print(f"    Stop reason   : {response.get('stopReason')}")

    except Exception as e:
        print(f"  ERROR: {e}")

    print("=" * 70)

# ── Grand total ────────────────────────────────────────────────────────────────
print(f"\n{'=' * 70}")
print(f"  GRAND TOTAL ACROSS ALL {len(test_cases)} TESTS")
print(f"{'=' * 70}")
print(f"  Total input tokens  : {total_input_tokens}")
print(f"  Total output tokens : {total_output_tokens}")
print(f"  Total tokens used   : {total_tokens}")
print(f"{'=' * 70}")