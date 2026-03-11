from fastapi import Depends,HTTPException,APIRouter
from database import get_db
from sqlalchemy.orm import Session
from models.user import User
from utils import hash_password,verify_password
from schemas import UserLogin,UserCreate,Token
from auth_utils import create_access_token
from fastapi.security import OAuth2PasswordRequestForm

router=APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/register")
def register(user:UserCreate,db:Session=Depends(get_db)):
    existing_user=db.query(User).filter(User.email==user.email).first()

    if existing_user:
        raise HTTPException(400 , "Email already registered")
    
    new_user=User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message" : "User registered successfully!"}

@router.post("/login",response_model=Token)
def login(form_Data:OAuth2PasswordRequestForm=Depends() ,db:Session=Depends(get_db)):
    check_user=db.query(User).filter(User.email==form_Data.username).first()

    if not check_user:
        raise HTTPException(400,"Invalid Email or Password")
    
    if not verify_password(form_Data.password,check_user.password):
        raise HTTPException(400,"Invalid Email or Password")
    
    token=create_access_token({"user_id":check_user.id,"role":check_user.role})

    return {"access_token":token,"token_type":"bearer"}