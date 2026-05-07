from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
import os
from dotenv import load_dotenv
import json
from datetime import datetime
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProductInput(BaseModel):
    product_name: str
    category: str
    product_use: str
    target_market: str
    language: str

@app.get("/")
def home():
    return {"message": "ViraAds AI Backend Running"}
def get_memory_examples():
    try:
        with open("scripts_memory.json", "r", encoding="utf-8") as f:
            lines = f.readlines()[-3:]
            examples = [json.loads(line)["script"] for line in lines]
            return "\n\n".join(examples)
    except:
        return ""
@app.post("/generate-script")
def generate_script(data: ProductInput):
    memory_examples = get_memory_examples()
    prompt = f"""
You are ViraAds AI, a senior direct-response video ads strategist for e-commerce.
Here are some of your past scripts:
{memory_examples}

Create a better and more converting version than the previous examples.
Create a HIGH-CONVERTING UGC video ad script for:

Product: {data.product_name}
Category: {data.category}
Problem / use: {data.product_use}
Target market: {data.target_market}
Output language: {data.language}

IMPORTANT RULES:
- Write ONLY in the requested output language.
- Make it suitable for Facebook Ads and TikTok Ads.
- Duration: 35 to 50 seconds.
- Use a natural UGC style, not corporate.
- Avoid exaggerated medical promises.
- If the product is health/supplement related, use compliant wording like “helps support”, “may help”, “supports comfort”.
- Make the copy adapted to the target market culture.
- If market is Morocco, include COD psychology: pay on delivery, fast delivery, limited stock, simple order.
- Make the first 3 seconds very strong.

OUTPUT FORMAT:

1. BIG IDEA:
One short winning angle.

2. HOOK OPTIONS:
Give 5 hooks.

3. FINAL UGC SCRIPT:
Scene-by-scene script with:
- Scene number
- Visual direction
- Voice-over
- On-screen text

4. CTA:
Give 3 CTA options.

5. VIDEO PROMPTS:
Give 5 AI video/image generation prompts adapted to the scenes.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.9
    )

    script = response.choices[0].message.content

    data_to_save = {
        "product": data.product_name,
        "category": data.category,
        "problem": data.product_use,
        "market": data.target_market,
        "language": data.language,
        "script": script,
        "timestamp": datetime.now().isoformat()
    }

    try:
        with open("scripts_memory.json", "a", encoding="utf-8") as f:
            f.write(json.dumps(data_to_save, ensure_ascii=False) + "\n")
    except:
        pass

    return {"script": script}
@app.post("/generate-image")
def generate_image(prompt: dict):
    image_prompt = prompt.get("prompt", "")

    response = client.images.generate(
        model="gpt-image-1",
        prompt=image_prompt,
        size="1024x1536"
    )

    image_base64 = response.data[0].b64_json

    return {"image": image_base64}