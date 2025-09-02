from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, database, models

def create(request : schemas.Blog, current_user: models.User, db: Session):
    new_blog = models.Blog(
        title = request.title,
        content = request.content,
        user_id = current_user.id,
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def get_all_blogs(db: Session):
    blogs = db.query(models.Blog).join(models.User).all()
    all_blogs_with_user = []
    for blog in blogs:
        user_name = db.query(models.User).filter(models.User.id == blog.user_id).first().username
        all_blogs_with_user.append({
            "username": user_name,
            "title": blog.title,
            "content": blog.content,
        })
    return all_blogs_with_user

def user_blogs(current_user: models.User, db: Session):
    blogs = db.query(models.Blog).filter(models.Blog.user_id == current_user.id).all()
    if blogs is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blogs

def update_blog(blog_title : str, request : schemas.Blog, current_user: models.User, db: Session):
    blog = db.query(models.Blog).filter(models.Blog.title == blog_title).first()
    if blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    if blog.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this blog")
    blog.title = request.title
    blog.content = request.content
    db.commit()
    return blog

def delete_blog(blog_title : str, request : schemas.Blog, current_user: models.User, db: Session):
    blog = db.query(models.Blog).filter(models.Blog.title == blog_title).first()
    if blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    if blog.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this blog")
    db.delete(blog)
    db.commit()
    return {"Status" : f" Blog with title {blog_title} is deleted successfully"}