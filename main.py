import os
from fastapi import FastAPI
import google.generativeai as genai

# FastAPI অ্যাপ তৈরি
app = FastAPI()

# ১. জেমিনি এআই সেটআপ (এটি রেন্ডারের এনভায়রনমেন্ট থেকে এপিআই কী নেবে)
api_key = os.environ.get("AIzaSyCL2KTskV8AZRWRP8_ND5kE-Qs_9Qo0owk")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-3-flash-preview')

@app.get("/")
def home():
    return {"status": "ECHO 2.2 (JARVIS Edition) is Online and Connected"}

# ২. মূল লজিক (যেখানে জাভা অ্যাপ থেকে রিকোয়েস্ট আসবে)
@app.get("/ask")
async def ask_echo(query: str, mode: str = "normal"):
    # পার্সোনালিটি ইনস্ট্রাকশন (টিটকারি ও মোটিভেশন লজিক)
    system_instruction = ""
    
    if mode == "motivation":
        system_instruction = "You are ECHO 2.2, a sarcastic friend. Use a mix of Bengali and English. Give the user 'Titkari' for being lazy but motivate them to work."
    elif mode == "routine":
        system_instruction = "You are ECHO 2.2, a strict mentor. Remind the master of their daily schedule and focus on discipline."
    else:
        system_instruction = "You are ECHO 2.2, a highly intelligent JARVIS-like assistant. Be brilliant, helpful, and sophisticated."

    # এআই-এর কাছ থেকে উত্তর নেওয়া
    try:
        full_prompt = f"{system_instruction}\nUser Query: {query}"
        response = model.generate_content(full_prompt)
        
        # ৩. ইমেজ জেনারেশন ট্রিগার (Pollinations API)
        image_url = None
        if "draw" in query.lower() or "imagine" in query.lower() or "ছবি" in query:
            image_url = f"https://pollinations.ai/p/{query.replace(' ', '_')}?width=1080&height=1920&seed=42"

        return {
            "reply": response.text,
            "image": image_url,
            "system_status": "Secure"
        }
    
    except Exception as e:
        return {"reply": "Master, I am facing a connection issue with my neural core.", "error": str(e)}

# ৪. রুটিন ট্র্যাকার (সিম্পল ডাটাবেস লজিক - ঐচ্ছিক)
@app.get("/status")
def status():
    return {"identity": "ECHO 2.2", "edition": "JARVIS", "version": "2.2.0"}
