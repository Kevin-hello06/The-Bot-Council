import ollama

for model in ["qwen3:8b", "llama3.1:8b", "mistral:7b"]:
    reply  = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": "In one sentence, who are you?"}],
    )
    print(f" Model: {model}: {reply['message']['content']}\n")