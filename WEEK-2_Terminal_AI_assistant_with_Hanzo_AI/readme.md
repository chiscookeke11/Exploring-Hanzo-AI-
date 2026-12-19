(venv) C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI>python hx.py
404
Traceback (most recent call last):
File "C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI\hx.py", line 24, in <module>
print(response.json()["choices"][0]["message"]["content"])
~~~~~~~~~~~~~~~^^^^^^^^^^^
KeyError: 'choices'

(venv) C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI>pip install -r requirements.txt
Requirement already satisfied: requests in .\venv\Lib\site-packages (from -r requirements.txt (line 1)) (2.34.2)
Requirement already satisfied: python-dotenv in .\venv\Lib\site-packages (from -r requirements.txt (line 2)) (1.2.4)
Requirement already satisfied: charset_normalizer<4,>=2 in .\venv\Lib\site-packages (from requests->-r requirements.txt (line 1)) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in .\venv\Lib\site-packages (from requests->-r requirements.txt (line 1)) (3.22)
Requirement already satisfied: urllib3<3,>=1.26 in .\venv\Lib\site-packages (from requests->-r requirements.txt (line 1)) (2.8.1)
Requirement already satisfied: certifi>=2023.5.7 in .\venv\Lib\site-packages (from requests->-r requirements.txt (line 1)) (2026.11.20)

[notice] A new release of pip is available: 26.1.1 -> 26.3.1
[notice] To update, run: python.exe -m pip install --upgrade pip

(venv) C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI>
(venv) C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI>
(venv) C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI>python hx.py
404
Traceback (most recent call last):
File "C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI\hx.py", line 24, in <module>
print(response.json()["choices"][0]["message"]["content"])
~~~~~~~~~~~~~~~^^^^^^^^^^^
KeyError: 'choices'

(venv) C:\Users\USER\Desktop\Hanzo projects\WEEK-2_Terminal_AI_assistant_with_Hanzo_AI>

import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ["HANZO_API_KEY"]

response = requests.post(
"https://api.hanzo.ai/v1/chat/completions",
headers={"Authorization": f"Bearer {api_key}"},
json={
"model": "zen-bolt",
"max_tokens": 1000,
"messages": [
{"role": "system", "content": "Answer in exactly one short sentence"},
{"role": "user", "content": "SyntaxError: invalid syntax"},
]
},
timeout=60,
)

print(response.status_code)
print(response.json()["choices"][0]["message"]["content"])

please help
