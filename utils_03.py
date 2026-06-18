import requests

def call_lmstudio_model(model, messages):
    url = "http://localhost:1234/v1/chat/completions"

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.7,
        "stream": False
    }

    response = requests.post(
        url,
        json=payload,
        headers={"Content-Type": "application/json"}
    )

    if response.status_code != 200:
        return f"ERROR: {response.status_code} - {response.text}"

    result = response.json()
    return result["choices"][0]["message"]["content"]


if __name__ == "__main__":
    prompt = input("Enter your question: ")
    model = "DeepSeek R1 Distill Qwen 7B"

    messages = [
        {"role": "user", "content": prompt}
    ]

    response = call_lmstudio_model(model, messages)
    print(f"Response is: {response}")