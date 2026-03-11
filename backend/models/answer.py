from database import Base
from sqlalchemy import Column , String,Integer,ForeignKey



class Answer(Base):
    __tablename__="answers"

    id=Column(Integer,primary_key=True,index=True)
    question_id=Column(Integer,ForeignKey("questions.id"),nullable=False)
    correct_answer=Column(String,nullable=False)
