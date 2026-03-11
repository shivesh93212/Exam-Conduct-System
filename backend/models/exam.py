from database import Base
from sqlalchemy import Column,Integer,String,Date,ForeignKey


class Exam(Base):
    __tablename__="exams"

    id=Column(Integer,primary_key=True,index=True)
    title=Column(String,nullable=False)
    subject=Column(String,nullable=False)
    date=Column(Date,nullable=True)
    duration=Column(Integer,nullable=False)
    created_by=Column(Integer,ForeignKey("users.id"))

