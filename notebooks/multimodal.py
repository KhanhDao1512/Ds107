from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import os
from base64 import b64encode

# 1. Điền API Key của bạn
os.environ["GOOGLE_API_KEY"] = "AIzaSyCdaAh3SLMgYzRSrDIyjLUIztiGVbQTkmg"

# 2. Khởi tạo mô hình (Nên dùng bản 2.5 Flash vì nó xử lý ảnh cực nhanh và thông minh)
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

# 3. Chuẩn bị Link ảnh (Bạn có thể thay bằng link ảnh khác trên mạng)
# Đổi từ link Wikimedia sang link của Google Storage
image_url = "https://storage.googleapis.com/generativeai-downloads/images/scones.jpg"
print("Đang gửi ảnh và câu hỏi cho AI, vui lòng đợi vài giây...")

# 4. Tạo HumanMessage chứa CẢ CHỮ VÀ ẢNH
message = HumanMessage(
    content=[
        # Khối 1: Câu lệnh (Text)
        {
            "type": "text",
            "text": "Hãy miêu tả chi tiết bức ảnh này. Trong ảnh có những món ăn nào?",
        },
        # Khối 2: Hình ảnh (Image URL)
        {
            "type": "image",
            "base64": b64encode(open("notebooks\\Khogamixi.jpg", "rb").read()),
            "mime_type": "image/jpeg",
        },
    ]
)

# 5. Gửi tin nhắn cho AI và in kết quả
response = model.invoke([message])

print("\n=== AI TRẢ LỜI ===")
print(response.content)
