from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CoursesCreate(BaseModel):
    id: int
    code: str
    name: str
    duration: int
    fee: int

@app.post("/courses")
def add_course(course: CoursesCreate):
    for cs in courses:
        if cs['code'] == course.code:
            raise HTTPException (status_code=400, detail="code không được trùng")

    if course.name.strip() == "":
        raise HTTPException (status_code=400, detail="name không được để trống")
    
    if course.duration <= 0:
        raise HTTPException (status_code=400, detail="duration phải lớn hơn 0")
    
    if course.fee < 0:
       raise HTTPException (status_code=400, detail="fee phải lớn hơn hoặc bằng 0")
    
    new_course = {"id": len(courses) + 1, "code": course.code, "name": course.name, "duration": course.duration, "fee": course.fee}

    courses.append(new_course)

    raise HTTPException (status_code=200, detail="Thêm khóa học thành công")

@app.get("/courses")
def get_all_courses():
    return courses

@app.get("/courses/search")
def search_course(keyword: Optional[str] = None, min_fee: Optional[int] = None, max_fee: Optional[int] = None):
    lst = courses

    if keyword:
        lst = []

        for cs in courses:
            if keyword.lower() in cs["name"].lower() or keyword.lower() in cs["code"].lower():
                lst.append(cs)

    if min_fee:
        lst_2 = []

        for cs in lst:
            if cs["fee"] >= min_fee:
                lst_2.append(cs)

        lst = lst_2

    if max_fee:
        lst_2 = []

        for c in lst:
            if c["fee"] <= max_fee:
                lst_2.append(c)

        lst = lst_2

    return lst

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for cs in courses:
        if cs['id'] == course_id:
            return cs
    raise HTTPException (status_code=404, detail="Không tìm thấy khóa học")

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: CoursesCreate):
    for index, cs in enumerate(courses):
        if cs['id'] == course_id:
            for c in courses:
                if c['code'] == course.code and c["id"] != course_id:
                    raise HTTPException (status_code=400, detail="code không được trùng")

            if course.name.strip() == "":
                raise HTTPException (status_code=400, detail="name không được để trống")
                
            if course.duration <= 0:
                raise HTTPException (status_code=400, detail="duration phải lớn hơn 0")
                
            if course.fee < 0:
                raise HTTPException (status_code=400, detail="fee phải lớn hơn hoặc bằng 0")
            
            new_course = {"id": course_id, "code": course.code, "name": course.name, "duration": course.duration, "fee": course.fee}

            courses[index] = new_course
            return {"message": "cập nhật thành công"}
    
    raise HTTPException (status_code=404, detail="Không tìm thấy khóa học cần cập nhật")

@app.delete("/courses/{course_id}")
def del_course(course_id: int):
    for cs in courses:
        if cs['id'] == course_id:
            courses.remove(cs)
            return {"message": "Xóa thành công"}
    
    raise HTTPException (status_code=404, detail="Không tìm thấy khóa học cần xóa")

