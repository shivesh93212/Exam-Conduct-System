from fastapi import APIRouter,Depends
from dependencies import get_current_user

router = APIRouter(prefix="/student",tags=["Student"])

@router.get("/me")
def student_profile(current_user=Depends(get_current_user)):
    return {
        "id":current_user.id,
        "name":current_user.name,
        "email":current_user.email,
        "role" : current_user.role
    }