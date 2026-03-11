from pydantic import BaseModel,EmailStr
from datetime import date
from typing import List


# ---------------- USER MODELS ----------------

class UserCreate(BaseModel):
    name:str
    email:EmailStr
    password:str
    role:str= "student"   # ✅ correct (default role)


class UserLogin(BaseModel):
    email:EmailStr
    password:str


class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    role:str

    class Config:
        from_attributes=True   # ✅ correct (SQLAlchemy object ko Pydantic me convert karta hai)

        
class Token(BaseModel):
    access_token:str
    token_type:str


# ---------------- EXAM MODELS ----------------

# ⚠️ Create model me Config ki zaroorat nahi hoti
# ye mostly Response model me use hota hai

class ExamCreate(BaseModel):
    title:str
    subject:str
    date:date
    duration:int
    created_by:str   

class ExamUpdate(BaseModel):
    title:str | None=None
    subject:str | None=None
    date:date | None=None
    duration:int | None=None


class ExamResponse(BaseModel):
    id:int
    title:str
    subject:str
    date:date
    duration:int
    created_by:str

    class Config:
        from_attributes=True   # ✅ correct


        
# ---------------- QUESTION MODELS ----------------

class QuestionCreate(BaseModel):
    question:str
    marks:int
    options:List[str]      # ✅ correct (list of options)
    correct_answer:str

    #


class QuestionResponse(BaseModel):
    id:int
    question:str
    marks:int
    options:str 


    class Config:
        from_attributes=True


# ---------------- RESULT MODELS ----------------

class ResultCreate(BaseModel):
    user_id:int
    question_id:int
    selected_answer:int

   


class ResultResponse(BaseModel):
    id:int
    user_id:int
    question_id:int
    selected_answer:int

    class Config:
        from_attributes=True


# ---------------- ANSWER MODELS ----------------

class AnswerCreate(BaseModel):
    question_id:int
    correct_answer:str

   


class AnswerResponse(BaseModel):
    id:int
    question_id:int
    correct_answer:str

    class Config:
        from_attributes=True