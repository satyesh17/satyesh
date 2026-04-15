# LinkedIn Post Draft

---

🧪 **I ran a structured evaluation of LLM inference parameters on AWS Bedrock — here's what the data actually showed.**

I've been exploring how `temperature`, `top_p`, and `top_k` affect the outputs of Claude Opus 4.5 via the AWS Bedrock Converse API. I wrote two Python scripts using `boto3` to systematically test these parameters and logged every response, token count, and latency.

Here are my honest takeaways:

---

**📌 Temperature — less impactful than you'd think**

I swept temperature from 0.1 (highly deterministic) all the way to 1.0 (most random). The responses were structurally almost identical. Yes, there were minor phrasing differences, but the content, tone, and length barely shifted. For the same prompt, token output ranged only from 151 to 194 across the full temperature range — not the dramatic creativity jump most people expect.

**The takeaway:** For well-defined factual tasks, temperature alone is a blunt instrument.

---

**📌 top_p vs top_k — this one surprised me**

When I ran `top_p` *without* a `top_k` ceiling, the responses genuinely became more expressive — new vocabulary, richer context, additional details the model hadn't included before. Compare that to configs where `top_k` was applied alongside `top_p`: the hard vocabulary cap that `top_k` imposes effectively *overrides* the diversity that `top_p` tries to unlock.

**The takeaway:** `top_p` is a more nuanced dial for diversity. `top_k` is a blunt vocabulary ceiling — useful for constraint, but it can suppress the expressiveness you actually want.

---

**📌 Token counts tell the story**

Across comparable test cases, pure `top_p` sampling consistently produced **more output tokens** than configurations using `top_k`. Fewer vocabulary restrictions → more natural, flowing language → slightly longer responses. This is a useful signal if you're optimising for richness vs. conciseness.

---

**🛠 Tech stack used:**
- AWS Bedrock Converse API
- `boto3` (Python)
- Model: `claude-opus-4-5` (via cross-region inference)
- 14 total test configurations, same prompt across all

I've open-sourced the scripts and raw log files on GitHub so you can reproduce these experiments with your own prompts.

🔗 GitHub: https://github.com/satyesh17/satyesh

---

If you're building on top of foundation models and tuning inference parameters, I'd love to hear what patterns you've seen. Have you found cases where temperature *does* make a dramatic difference? Drop it in the comments 👇

#AWS #Bedrock #GenerativeAI #LLM #Claude #MLEngineering #CloudAI #PythonDevelopment #AIEngineering #FoundationModels
