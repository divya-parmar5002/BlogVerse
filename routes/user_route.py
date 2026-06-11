from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from dependencies.database import get_db
from schemas.user_schema import UserCreate,UserResponse
from services.user_service import get_all_user_service,get_user_by_id_service,delete_user_service
from dependencies.admin_only import admin_only

router_user=APIRouter(
    prefix="/user",
    tags=['User']
)



@router_user.get('/',response_model=list[UserResponse])
def get_all_users(db:Session=Depends(get_db),admin=Depends(admin_only)):
    return get_all_user_service(db)

@router_user.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return get_user_by_id_service(user_id, db)

@router_user.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return delete_user_service(user_id, db)


