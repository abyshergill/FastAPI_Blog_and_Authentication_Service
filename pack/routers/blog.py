from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import schemas, models, database, oauth2password
from ..repository import blog

router = APIRouter(
    prefix="/blog",
    tags=['Blog Section']
)

get_db = database.get_db
get_current_user = oauth2password.get_current_user

@router.get('/all', response_model=list[schemas.GetAllBlogReponse])
def get_all_blogs(db: Session = Depends(get_db)):
    return blog.get_all_blogs(db)

@router.post('/create', response_model=schemas.BlogResponse)
def create(request : schemas.Blog, current_user: models.User = Depends(get_current_user), db:Session = Depends(get_db)):
    return blog.create(request, current_user, db)

@router.get('/myblogs', response_model=list[schemas.BlogResponse])
def user_blogs(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return blog.user_blogs(current_user, db)

@router.put('/update/{blog_title}', response_model=schemas.BlogResponse)
def update_blog(blog_title : str, request : schemas.Blog, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return blog.update_blog(blog_title, request, current_user, db)

@router.delete('/delete/{blog_title}')
def delete_blog(blog_title : str, request : schemas.Blog, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return blog.delete_blog(blog_title, request, current_user, db)
