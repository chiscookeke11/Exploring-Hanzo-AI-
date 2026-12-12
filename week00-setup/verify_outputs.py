import os, base64, requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.environ["HANZO_API_KEY"]
BASE = "https://api.hanzo.ai"
H = {"Authorization": f"Bearer {KEY}"}

def limits(tag):
    r = requests.get(BASE + "/v1/ai/limits", headers=H, timeout=30)
    print(f"\n--- limits {tag} (HTTP {r.status_code}) ---\n{r.text[:1500]}\n")

limits("before")

for m in ["zen-bolt", "hanzo/zen", "enso"]:
    try:
        r = requests.post(BASE + "/v1/chat/completions", headers=H, timeout=120, json={
            "model": m, "max_tokens": 800,
            "messages": [{"role": "user", "content": "Say hi in 3 languages."}]})
        d = r.json()
        msg = d["choices"][0]["message"]
        print(m, r.status_code,
              "| content:", msg.get("content"),
              "| reasoning chars:", len(msg.get("reasoning_content") or ""),
              "| usage:", d.get("usage"))
    except Exception as e:
        print(m, "failed:", e, r.text[:200])

r = requests.post(BASE + "/v1/images/generations", headers=H, timeout=120,
                  json={"model": "iro", "prompt": "a simple red apple on a table"})
open("apple.jpg", "wb").write(base64.b64decode(r.json()["data"][0]["b64_json"]))
print("saved apple.jpg")

r = requests.post(BASE + "/v1/audio/speech", headers=H, timeout=120,
                  json={"model": "zen-voice", "input": "Hello from Enugu."})
open("hello.mp3", "wb").write(r.content)
print("saved hello.mp3")

limits("after")