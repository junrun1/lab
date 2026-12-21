import os
import time
import uuid
import shutil
from pathlib import Path

from fastapi import APIRouter, UploadFile,File

from app.common.exceptions import BusinessException
from app.common.response import Response
from app.config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE, UPLOAD_DIR
from app.schemas.file import FileResponse

router=APIRouter(prefix="/files",tags=["文件管理"])

@router.post("/upload")
def upload(file:UploadFile = File(...)):
    """文件上传的接口"""
    if not file.filename:
        raise BusinessException(message="文件名不能为空")

    #获取文件名
    original_name=os.path.basename(file.filename)
    #获取文件后缀
    ext=Path(original_name).suffix.lower()

    if ext not in ALLOWED_EXTENSIONS:
        raise BusinessException(message=f"不支持的文件后缀:{ext}")

    if file.size is None or file.size>MAX_FILE_SIZE:
        raise BusinessException(message=f"文件不能超过{MAX_FILE_SIZE // 1024 // 1024}MB")

    #设置唯一文件名称
    disk_name=f"{int(time.time()*1000)}_{uuid.uuid4().hex[:8]}{ext}"
    save_path=UPLOAD_DIR / disk_name
    with open(save_path,"wb") as f:
        shutil.copyfileobj(file.file,f)
    return Response.success(
        data=FileResponse(original_name=original_name,disk_name=disk_name,size=file.size,url=f"/uploads/{disk_name}")
    )

    