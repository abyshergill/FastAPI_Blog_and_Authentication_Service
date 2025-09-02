from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session

from .. import schemas, models, database, oauth2password

from ..repository import user

router = APIRouter(
    prefix="/user",
    tags=['User Section']
)

get_db = database.get_db
get_current_user = oauth2password.get_current_user

@router.post('/register', response_model=schemas.UserResponse)
def Create_New_User_Account(request : schemas.User, db: Session = Depends(get_db)):
    return user.create_user(request, db )

# current_user: models.User = Depends(get_current_user)  this part esure the user must be authenicated 
@router.delete('/delete/{user_name}', response_model=None)
def Delete_User_Account(user_name : str, current_user: models.User = Depends(get_current_user),  db:Session = Depends(get_db)):
    return user.delete_user(user_name, db)

@router.get('/myinfo', response_model=schemas.UserResponse)
def Get_Current_User(current_user: models.User = Depends(get_current_user)):
    return current_user
