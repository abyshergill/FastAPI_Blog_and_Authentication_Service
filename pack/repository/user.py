from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, database, models, hashing

get_db = database.get_db
Hash = hashing.Hash

def create_user(request : schemas.User, db: Session):
    new_user = models.User(
    username = request.username,
    password = Hash.bcrypt(request.password),
    email = request.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def delete_user(user_name : str, db: Session):
    username = db.query(models.User).filter(models.User.username == user_name).first()
    if username is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User Name : {user_name},  Do Not Exists, Kindly Choose Vaild User name")
    db.delete(username)
    db.commit()
    return { "Status" : f"{user_name} is deleted successfully"}

