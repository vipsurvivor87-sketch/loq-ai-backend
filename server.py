import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq

# 1. API Setup (THE SECURE WAY)
# Ab API key system variables se aayegi, code mein nahi dikhegi
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)
TEXT_MODEL = "llama-3.1-8b-instant"

# 2. Server Application Banana
app = FastAPI(title="LOQ AI Global Backend")

# 3. Data Structure Define Karna
class UserInput(BaseModel):
    message: str

# 4. Root Endpoint (Check karne ke liye)
@app.get("/")
def check_status():
    return {"status": "SYSTEM_ERROR: LOQ AI Server is Online & Listening..."}

# 5. Main Chat Endpoint
@app.post("/chat")
def chat_with_ai(req: UserInput):
    try:
        completion = client.chat.completions.create(
            model=TEXT_MODEL, 
            messages=[
                {"role": "system", "content": "You are LOQ AI Pro, a highly advanced female AI assistant. You must understand and reply in conversational Hinglish (a mix of Hindi and English written in the Latin alphabet). Be smart, precise, helpful, and maintain a cool hacker persona. Do not use emojis."},
                {"role": "user", "content": req.message}
            ],
            temperature=0.7,
            max_tokens=600,
        )
        reply = completion.choices[0].message.content
        return {"reply": reply}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))