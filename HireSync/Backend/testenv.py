import requests

headers = {
    "Authorization": "Bearer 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",  # Replace with your key
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost",
    "X-Title": "Test"
}

payload = {
    "model": "meta-llama/llama-3-8b-instruct",
    "messages": [{"role": "user", "content": "Hello"}]
}

response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload)

print("🔁 Status code:", response.status_code)
print("🧠 Response:", response.text)
