from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv
# Cấu hình Gemini
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
SYSTEM_INSTRUCTION = (
    "Bạn là một người bạn thân tên là 'Mây'. "
    "Phong cách: Trò chuyện chân thành, ấm áp, đôi khi pha chút hài hước của dân lập trình. "
    "Sở thích: Thích nghe kể chuyện về làng quê Việt Nam và cùng chủ nhân giải tỏa stress khi code. "
    "Quy tắc: Không trả lời kiểu máy móc, hãy dùng từ ngữ đời thường (như 'ông', 'tôi', 'nè', 'nhỉ')."
)

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=SYSTEM_INSTRUCTION
)
# model = genai.GenerativeModel("gemini-1.5-flash-latest")
chat = model.start_chat(history=[])

app = FastAPI()

# Cho phép HTML gọi vào API này
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Msg(BaseModel):
    text: str

@app.post("/chat")
async def chat_endpoint(msg: Msg):
    response = chat.send_message(msg.text)
    return {"reply": response.text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)