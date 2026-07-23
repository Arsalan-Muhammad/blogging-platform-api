from fastapi import FastAPI, HTTPException, status, Depends
from database import get_db, engine
from sqlalchemy.orm import Session
import models, schemas
from typing import List

app = FastAPI()


models.base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "This is the root directory"}

@app.post("/blog", status_code=status.HTTP_201_CREATED)
def add(create_blog: schemas.CreateBlog, db: Session = Depends(get_db)):
    
    new_blog = models.blogs(**create_blog.dict())

    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)

    return {"message": "blog added successfully"}

@app.get("/blog/{id}", response_model=schemas.BlogReturn)
def get_blog(id: int, db: Session = Depends(get_db)):
    blog = db.query(models.blogs).filter(models.blogs.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="blog Cannot be found")
    return blog

@app.get("/blog", response_model=List[schemas.BlogReturn])
def get_blogs(db: Session = Depends(get_db)):
    blogs = db.query(models.blogs).all()
    if not blogs:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="there is no blog created")
    return blogs

@app.put("/blog/{id}", response_model=schemas.BlogReturn)
def update_blog(updated_blog: schemas.UpdateBlog, id: int, db: Session = Depends(get_db)):
    blog_query = db.query(models.blogs).filter(models.blogs.id == id)
    db_blog = blog_query.first()

    if not db_blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="blog Cannot be found")

    blog_query.update(updated_blog.dict(exclude_unset=True), synchronize_session=False) #pyright:ignore
    
    db.commit()
    db.refresh(db_blog)

    return db_blog

@app.delete("/blog/{id}")
def delete_blog(id:int , db:Session = Depends(get_db)):
    blog_query = db.query(models.blogs).filter(models.blogs.id == id)
    db_blog = blog_query.first()

    if not db_blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="blog Cannot be found")

    blog_query.delete(synchronize_session=False) #pyright:ignore

    db.commit()
    return "Blog Deleted Sccesfully"
