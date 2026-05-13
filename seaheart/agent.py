import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

# Cấu hình Gemini
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)

# 2. Thiết lập "Linh hồn" cho Agent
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

# 3. Quản lý trí nhớ (Memory) đơn giản
MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_memory(history):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

# 4. Vòng lặp trò chuyện
def start_chat():
    history = load_memory()
    # Khởi tạo phiên chat với lịch sử cũ
    chat_session = model.start_chat(history=history)
    
    print("Mây: Chào ông, hôm nay thế nào? Có gì kể tui nghe không? (Gõ 'exit' để nghỉ nhé)")
    
    while True:
        user_input = input("Bạn: ")
        if user_input.lower() in ["exit", "quit", "tạm biệt"]:
            save_memory([{"role": m.role, "parts": [m.parts[0].text]} for m in chat_session.history])
            print("Mây: Nghỉ ngơi đi nhé, tui vẫn ở đây chờ ông. Bye bye!")
            break
            
        response = chat_session.send_message(user_input)
        print(f"Mây: {response.text}")

if __name__ == "__main__":
    start_chat()