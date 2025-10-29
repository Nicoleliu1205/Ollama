import subprocess

def ask_local_llm(prompt, model="llama3"):
    """
    调用本地Ollama模型执行Prompt。
    模型可用：llama3, phi3, mistral, etc.
    """
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt.encode("utf-8"),
        capture_output=True
    )
    return result.stdout.decode("utf-8")
