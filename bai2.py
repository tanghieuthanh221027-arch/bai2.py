#code đã sửa
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_student():
    return students

# endpoint hiện tại trong đoạn code này là : @app.get("/students")
# khi gọi GET /students lại bị lỗi 404 Not Found vì chưa tạo endpoint nào có tên URL là students cả
# tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên vì endpoint chỉ để lấy 1 sinh viên , còn yêu cầu đầu bài phải hiển thị full danh sách sinh viên
# dòng return students[0] chưa đúng với yêu cầu nghiệp vụ chỉ trả về sinh viên ở vị trí index = 0 chứ không lấy hết toàn bộ sinh viên
# API đúng theo yêu cầu khách hàng nên có đường dẫn là : 
# @app.get("/students")
# def get_student():
#    return students