import ollama

# Prompt to compare
prompt = "Explain quantum computing to a 10-year-old"

# Models to compare
models = {
    "deepseek-r1:8b": "DeepSeek R1 8B",
    "qwen3:8b": "Qwen3 8B"
}

responses = {}

# Generate responses
for model_id, model_name in models.items():
    print(f"🔍 Querying {model_name}...")
    response = ollama.chat(
        model=model_id,
        messages=[{"role": "user", "content": prompt}]
    )
    responses[model_name] = response['message']['content']

# Save to Markdown
with open("ollama_comparison.md", "w", encoding="utf-8") as f:
    f.write("# LLM Response Comparison (Ollama)\n\n")
    f.write(f"**Prompt:** {prompt}\n\n")
    for model_name, content in responses.items():
        f.write(f"## {model_name}:\n")
        f.write(content.strip() + "\n\n")

print("✅ Saved comparison to `ollama_comparison.md`")
