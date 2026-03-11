from sqlalchemy import Column , Integer, String,ForeignKey
from database import Base



class Result(Base):
    __tablename__="results"

    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)
    question_id=Column(Integer,ForeignKey("questions.id"),nullable=False)
    selected_answer=Column(Integer,nullable=False)
    
