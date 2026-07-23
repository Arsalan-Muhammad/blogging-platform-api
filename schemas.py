from typing import List
from pydantic import BaseModel
from typing import Optional

class CreateBlog(BaseModel):
    title : str
    content : str
    cateogory : Optional[str]
    tags : list

class BlogReturn(BaseModel):
    title : str
    content : str
    cateogory : str
    tags : list
    class config():
        orm_mode = True   

class UpdateBlog(CreateBlog):
    pass       