from fastapi import FastAPI, status, Request, HTTPException
from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime, timezone

app = FastAPI()

# Dữ liệu nội bộ trong bộ nhớ tạm - Chứa các trường nhạy cảm
orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,      # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_DELL_01" # Nhạy cảm - Cấm lộ!
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,       # Nhạy cảm - Cấm lộ!
        "supplier_id": "SUP_LOGI_02"  # Nhạy cảm - Cấm lộ!
    }
]

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

class AllowedInformation(BaseModel):
    id: int
    customer_name: str
    total_amount: float

class APIResponse(BaseModel):
    statusCode : int
    message: str
    data: Optional[Any]
    error: Optional[str]
    timestamp: str
    path: str

def succes_annoucement (statusCode: int, message: str, data: Any, request: Request):
    return APIResponse (
        statusCode= statusCode,
        message= message,
        data= data,
        error= None,
        timestamp= datetime.now(timezone.utc).isoformat(),
        path= request.url.path
    )

def fail_announcement (statusCode: int, message: str, error: str, request: Request):
    raise HTTPException (
        status_code= statusCode,
        detail= {
            "status_code": statusCode,
            "message": message,
            "data": None,
            "error": error,
            "time_stamp": datetime.now(timezone.utc).isoformat(),
            "path": request.url.path
        }
    )

@app.get("/orders/{order_id}", response_model=APIResponse)
def get_order_detail(order_id: int, request: Request):
    for order in orders_db:
        if order["id"] == order_id:
            response_data = AllowedInformation(**order)
            return succes_annoucement(status.HTTP_200_OK, "Tìm thấy danh sách sinh viên", response_data, request) 
    return  fail_announcement(status.HTTP_404_NOT_FOUND, "ID không tồn tại trong danh sách!", "ORDER NOT FOUND", request)