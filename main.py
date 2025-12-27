""""
fastapi后端
"""
# 起手几个固定导入
import sys
import os
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 添加 autoglm 路径到 Python 路径
current_dir = os.path.dirname(os.path.abspath(__file__))
autoglm_path = os.path.join(current_dir, 'backend', 'autoglm')
if autoglm_path not in sys.path:
    sys.path.insert(0, autoglm_path)

# 创建FastAPI应用,主要是标题，描述，版本，url啥的，不写任何信息也行
app = FastAPI()
# CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 这里可以导入一些api模块作为路由
from backend.langgraph.chat_api import router as chat_router
# 再创建一个api路由
app.include_router(chat_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=False)