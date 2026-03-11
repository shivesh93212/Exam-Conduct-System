from fastapi import Depends ,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from database import get_db
from sqlalchemy.orm import Session
from auth_utils import verify_token
from models.user import User

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    payload=verify_token(token)

    if payload is None:
        raise HTTPException(401,"Invalid or expire token")
    
    user_id=payload.get("user_id")
    if user_id is None:
        raise HTTPException(401,"Token Invalid")
    
    user=db.query(User).filter(User.id==user_id).first()

    if not user:
        raise HTTPException(401, "User not Found")
    
    return user