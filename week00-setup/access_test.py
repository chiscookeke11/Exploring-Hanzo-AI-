import os, time, csv, requests
from dotenv import load_dotenv


load_dotenv()
KEY = os.environ["HANZO_API_KEY"]
BASE = "https://api.hanzo.ai"
H = {"Authorization": f"Bearer {KEY}"}
rows = []

def probe(label, path, body):
    t = time.time()

    try:
        r = requests.post(BASE + path, headers=H, json=body, timeout=120)
        status = r.status_code
        ctype = r.headers.get("content-type", "")
        if ctype.startswith(("application/json", "text")):
            note = r.text[:150].replace("\n", " ")

        else:
            note = f"non-text response ({ctype})"

    except Exception as e:
        status, note = "error", str(e)[:150]
    secs = round(time.time() -  t, 2)
    rows.append([label, status, secs, note])
    print(label, status, secs, note)





CHAT_MODELS  = [
    # marked free in `hanzo models list`
    "hanzo/zen", "zen-coder", "zen-bolt",
    "moonshotai/kimi-k3.1-pro",
    "mistralai/mistral-large-4-1t-a52b",
    "nvidia/nemotron-3-ultra-550b-a55b",
    "minimaxai/minimax-m3.1-flash",
    # marked not free: record the exact error
    "enso", "zen6-flash",
]


for m in CHAT_MODELS:
    probe(f"chat:{m}", "/v1/chat/completions", {
        "model": m,
        "max_tokens": 20,
        "messages": [{
            "role": "user",
            "content": "Say hi in 3 languages"
        }]
    })

probe("embeddings: zen-embedding", "/v1/embeddings",
      {"model": "zen-embedding", "input": "hello world"})
probe("image:iro", "/v1/images/generations",
      {"model": "iro", "prompt": "a simple red apple on a table"})
probe("speech:zen-voice", "/v1/audio/speech",
      {"model": "zen-voice", "input": "Hello from Enugu."})


with open("access_matrix.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["test", "status", "seconds", "note"]] + rows)
print("Saved access_matrix.csv")