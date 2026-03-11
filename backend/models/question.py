from database import Base
from sqlalchemy import Column,String,Integer,JSON


class Question(Base):
    __tablename__="questions"

    id=Column(Integer,primary_key=True,index=True)
    question=Column(String,nullable=False)
    marks=Column(Integer,nullable=False)
    options=Column(JSON,nullable=False)
    correct_answer=Column(String,nullable=False)