from sqlalchemy import Column, Integer, ForeignKey
from database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

class Past(Base) :

    __tablename__ = 'users'

    id = Column(Integer , primary_key=True , index=True)


    # this is how i can  design the database 

class Pastdata(Base) :

    __tablename__ = 'userdara'

    id : Mapped[int] = mapped_column(
        primary_key=True
    )  
    name : Mapped[str] = mapped_column(
        String(100)
    )

# class abc(Base):

#     # __tablename__ = 'userformedfata' 
#     #! this is will worked like need to create the alembic migration so that we need to worked right hence what i can dia s right hence right okay 

from dataclasses import dataclass

