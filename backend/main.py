from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base,engine
from models import user
from routers import auth ,student


app=FastAPI(title="Online Examination System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(student.router)

@app.get("/")
def home():
    return {"message": "Exam System Backend Running 🚀"}