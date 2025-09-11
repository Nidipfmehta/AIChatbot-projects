# # filename: chatbot_api.py

# import torch
# from transformers import AutoModelForCausalLM, AutoTokenizer
# from fastapi import FastAPI
# from pydantic import BaseModel
# import random, datetime

# # ---------------------------
# # Load model + tokenizer
# # ---------------------------
# MODEL_NAME = "microsoft/DialoGPT-medium"
# device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# print("Loading AI model... (this may take a minute)")
# tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
# model = AutoModelForCausalLM.from_pretrained(MODEL_NAME).to(device)

# # ---------------------------
# # FastAPI app
# # ---------------------------
# app = FastAPI(title="AI Chatbot API", version="1.0")

# # ---------------------------
# # Chat history storage
# # ---------------------------
# chat_history_ids = None
# MAX_CONTEXT = 512

# # ---------------------------
# # Request/Response models
# # ---------------------------
# class ChatRequest(BaseModel):
#     message: str

# class ChatResponse(BaseModel):
#     reply: str

# # ---------------------------
# # Rule-based fallback
# # ---------------------------
# def rule_based(user_input: str):
#     text = user_input.lower()
#     if "time" in text:
#         return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}."
#     if "date" in text:
#         return f"Today is {datetime.datetime.now().strftime('%A, %d %B %Y')}."
#     if "joke" in text:
#         return random.choice([
#             "Why don’t scientists trust atoms? Because they make up everything!",
#             "Why do programmers hate nature? Too many bugs.",
#             "Parallel lines have so much in common… it’s a shame they’ll never meet."
#         ])
#     if "reset" in text:
#         global chat_history_ids
#         chat_history_ids = None
#         return "Chat history cleared ✅"
#     return None

# # ---------------------------
# # API route
# # ---------------------------
# @app.post("/chat", response_model=ChatResponse)
# async def chat(request: ChatRequest):
#     global chat_history_ids

#     user_input = request.message.strip()
#     if not user_input:
#         return {"reply": "Please say something 🙂"}

#     # Rule-based response first
#     rb_reply = rule_based(user_input)
#     if rb_reply:
#         return {"reply": rb_reply}

#     # Encode input
#     new_input_ids = tokenizer.encode(
#         user_input + tokenizer.eos_token,
#         return_tensors="pt"
#     ).to(device)

#     # Append to history
#     bot_input_ids = (
#         torch.cat([chat_history_ids, new_input_ids], dim=-1)
#         if chat_history_ids is not None
#         else new_input_ids
#     )

#     # Truncate if too long
#     if bot_input_ids.shape[-1] > MAX_CONTEXT:
#         bot_input_ids = bot_input_ids[:, -MAX_CONTEXT:]

#     # Generate
#     chat_history_ids = model.generate(
#         bot_input_ids,
#         max_length=1000,
#         pad_token_id=tokenizer.eos_token_id,
#         no_repeat_ngram_size=3,
#         do_sample=True,
#         top_k=100,
#         top_p=0.7,
#         temperature=0.8
#     )

#     # Decode response
#     input_len = bot_input_ids.shape[-1]
#     generated_ids = chat_history_ids[0, input_len:]
#     response = tokenizer.decode(generated_ids, skip_special_tokens=True)

#     return {"reply": response}


# # http://127.0.0.1:5000/docs

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from fastapi import FastAPI
from pydantic import BaseModel
import random, datetime

MODEL_NAME = "microsoft/DialoGPT-medium"
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Loading AI Model...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME).to(device)

app = FastAPI(title="API chatbot by Nidip", version="1.0")

chat_history_ids = None
MAX_CONTENT = 512

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

def rule_based(user_input: str):
    text = user_input.lower()
    if "time" in text:
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}."
    if "date" in text:
        return f"Todays date is {datetime.datetime.date()}." # .strftime('%A, %d %B %Y')}."
    if "joke" in text:
        return random.choice([
            "Why don’t scientists trust atoms? Because they make up everything!",
            "Why do programmers hate nature? Too many bugs.",
            "Parallel lines have so much in common… it’s a shame they’ll never meet."
        ])
    if "reset" in text:
        global chat_history_ids
        chat_history_ids = None
        return "Chat History cleared"
    return None

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    global chat_history_ids