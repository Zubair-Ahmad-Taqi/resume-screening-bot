def call_llm(api_kind, api_key, model, system_prompt, user_prompt):
    if not api_key:
        return "[LLM disabled – provide API key]"
    import requests
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    if api_kind == "OpenRouter":
        url = "https://openrouter.ai/api/v1/chat/completions"
        payload = {"model": model or "qwen/qwen3-coder:free",
                   "messages": [{"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_prompt}],
                   "temperature": 0.2}
    else:  # OpenAI
        url = "https://api.openai.com/v1/chat/completions"
        payload = {"model": model or "gpt-4o-mini",
                   "messages": [{"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_prompt}],
                   "temperature": 0.2}
    resp = requests.post(url, headers=headers, json=payload)
    if resp.status_code == 200:
        return resp.json()["choices"][0]["message"]["content"]
    return f"[Error {resp.status_code}: {resp.text}]"
