from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Bật CORS cho phép giao diện HTML gọi API thành công
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Hoặc cho phép tất cả các nguồn truy cập
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)