
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from app.config import UPLOAD_DIR
from app.models.lab import Lab
from app.models.user import User
from app.models.equipment import Equipment
from app.database import Base,engine
from app.api import api
from starlette.middleware.cors import CORSMiddleware
from app.common.exceptions import (
    BusinessException,
    bussiness_exception_hadler,
    http_exception_hadler,
    validation_exception_hadler,
    global_exception_hadler
)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="智能实验室预约系统")

origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,    #允许的前端源
    allow_credentials=True,   #允许前端携带Authorization token
    allow_methods=["*"],     #允许所有请求方法GET POST PUT DELETE OPTIONS
    allow_headers=["*"]    #允许所有请求头

    )

app.include_router(api)

# 注册自定义异常
app.add_exception_handler(BusinessException,bussiness_exception_hadler)
app.add_exception_handler(HTTPException, http_exception_hadler)
app.add_exception_handler(RequestValidationError, validation_exception_hadler)
#全局的异常兜底，必须放在最后注册
app.add_exception_handler(Exception, global_exception_hadler)

#挂载静态的文件目录
app.mount("/uploads",StaticFiles(directory=UPLOAD_DIR),name="uploads")

@app.get("/")
def root():
    return {"message": "后端服务启动成功"}
