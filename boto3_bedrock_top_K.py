import os
import boto3

client = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

PROMPT = input("Enter your prompt: ")

test_cases = [
    {
        "label": "Low temperature (0.1) — precise & deterministic",
        "inferenceConfig": {"maxTokens": 256, "temperature": 0.1},
        "additionalFields":  {"top_k": 10},
    },
    {
        "label": "High temperature (1.0) — creative & varied",
        "inferenceConfig": {"maxTokens": 256, "temperature": 1.0},
        "additionalFields":  {"top_k": 250},
    },
    {
        "label": "Low top_p (0.5) — conservative sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.5},
        "additionalFields":  {"top_k": 10},
    },
    {
        "label": "High top_p (0.99) — diverse sampling",
        "inferenceConfig": {"maxTokens": 256, "topP": 0.99},
        "additionalFields":  {"top_k": 250},
    },
]

print("=" * 70)
print(f"PROMPT: {PROMPT}")
print("=" * 70)

total_input_tokens  = 0
total_output_tokens = 0
total_tokens        = 0

for i, case in enumerate(test_cases, 1):
    print(f"\n[Test {i}] {case['label']}")
    print(f"  inferenceConfig : {case['inferenceConfig']}")
    print(f"  top_k           : {case['additionalFields']['top_k']}")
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

            additionalModelRequestFields=case["additionalFields"],

            # ── Uncomment once you have a guardrail ID ─────────────────────
            # guardrailConfig={
            #     "guardrailIdentifier": "YOUR_GUARDRAIL_ID",
            #     "guardrailVersion":    "1",
            #     "trace":               "enabled",
            # },
        )

        # ── Response ───────────────────────────────────────────────────────
        output = response["output"]["message"]["content"][0]["text"]
        print(f"  Response      : {output}")

        # ── Token usage ────────────────────────────────────────────────────
        usage   = response["usage"]
        metrics = response.get("metrics", {})

        total_input_tokens  += usage["inputTokens"]
        total_output_tokens += usage["outputTokens"]
        total_tokens        += usage["totalTokens"]

        print(f"\n  Token usage:")
        print(f"    Input tokens  : {usage['inputTokens']}")
        print(f"    Output tokens : {usage['outputTokens']}")
        print(f"    Total tokens  : {usage['totalTokens']}")
        print(f"    Latency (ms)  : {metrics.get('latencyMs', 'N/A')}")
        print(f"    Stop reason   : {response.get('stopReason')}")

        # ── Guardrail trace ────────────────────────────────────────────────
        if "trace" in response:
            guardrail_trace = response["trace"].get("guardrail", {})
            if guardrail_trace:
                print(f"    Guardrail     : {guardrail_trace}")

    except Exception as e:
        print(f"  ERROR: {e}")

    print("=" * 70)

# ── Grand total across all test runs ──────────────────────────────────────────
print(f"\n{'=' * 70}")
print(f"  GRAND TOTAL ACROSS ALL {len(test_cases)} TESTS")
print(f"{'=' * 70}")
print(f"  Total input tokens  : {total_input_tokens}")
print(f"  Total output tokens : {total_output_tokens}")
print(f"  Total tokens used   : {total_tokens}")
print(f"{'=' * 70}")