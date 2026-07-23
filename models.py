from sqlalchemy import Column , Integer , String , ARRAY
from database import base

class blogs(base):
    __tablename__ = "blogs"
    id = Column(Integer , primary_key=True , nullable=False)
    title = Column(String , nullable=False)
    content = Column(String , nullable=False)
    cateogory = Column(String , nullable=False)
    tags = Column(ARRAY(String) , nullable=False)