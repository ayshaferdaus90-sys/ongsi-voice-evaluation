# Step 5: try one phrase yourself (needs a Cloudflare Workers AI account)
# This is a small example prompt, not the full prompt from the app.

import json
import os
import requests

# keep keys out of the code, set them as environment variables
ACCOUNT_ID = os.environ["CF_ACCOUNT_ID"]
API_TOKEN = os.environ["CF_API_TOKEN"]
MODEL = "@cf/qwen/qwen3-30b-a3b-fp8"

phrase = "২টি টি-শার্ট বিক্রি করেছি, প্রতিটি ৬৫০ টাকা"  # sold 2 t-shirts, 650 Taka each

prompt = """You get a Bangla sentence from a shop owner.
Return only JSON with these fields:
intent (sale, purchase, expense), product, quantity, unit_price, amount.
Use null for anything that is not said. /no_think"""

url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/{MODEL}"
body = {
    "messages": [
        {"role": "system", "content": prompt},
        {"role": "user", "content": phrase},
    ],
    "temperature": 0,
    "response_format": {"type": "json_object"},
}

reply = requests.post(url, json=body, headers={"Authorization": f"Bearer {API_TOKEN}"})
reply.raise_for_status()

text = reply.json()["result"]["response"]
# the answer can already be a dict or a text
data = text if isinstance(text, dict) else json.loads(text)
print(json.dumps(data, ensure_ascii=False, indent=2))

# the model only makes a draft, a person must confirm it before saving
