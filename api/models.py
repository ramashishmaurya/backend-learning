
from sqlalchemy import Column , String , Integer 

from database import Base

class USer(Base):

    __tablename__ = 'users'

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String(100))
    email = Column(String(100)  , unique=True)


    

