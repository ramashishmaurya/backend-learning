
from fastapi import FastAPI , Depends , HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import engine, Base, get_db
from models import User
from schema import UserCreate, UserResponse

from contextlib import asynccontextmanager

from fastapi.middleware.cors import CORSMiddleware 


from config import settings

#  above getting the '.env ' information from the valuable file okay 




# Create database tables
@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()



app = FastAPI(lifespan=lifespan)

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def home():
    return{
        'messages' : 'Async fastapi is running'
    }


@app.post('/users' , response_model=UserResponse)
async def create_user(
    user : UserCreate  , 
    db : AsyncSession = Depends(get_db)
):

    # check existing email 
    result = await db.execute(
        select(User).where(User.email == user.email) 
    )

    existing_user = result.scalar_one_or_none()

    if existing_user :
        raise(
            HTTPException(
                status_code=409 , 
                detail='Email already Registered'
            )
        )

    user_create  = User(
        name = user.name   , 
        email = user.email
    )

    db.add(user_create)

    await db.commit()

    await db.refresh(user_create)


    return user_create

# Getting the response based on user_id 


@app.get('/users/{user_id}' , response_model=UserResponse)
async def userinformationbyid(
    user_id : int  , 
    db: AsyncSession = Depends(get_db)
):

    result  = await db.execute(
        select(User).where(User.id == user_id)
    )

    user = result.scalar_one_or_none()

    if user is None :
        raise HTTPException(
            status_code=404 , 
            detail='users that not found'
        )

    return user


#  update someuser profile 

@app.put('/users/{user_id}' , response_model=UserResponse)
async def updateinformation(
    user_id : int , 
    user : UserCreate , 
    db: AsyncSession = Depends(get_db)
) :

    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    datauser = result.scalar_one_or_none()

    if datauser is None :

        raise HTTPException(
            status_code=409 , 
            detail='User is not available in database'
        )

    datauser.name = user.name

    await db.commit()
    await db.refresh(datauser)

    return datauser


import secrets

printkeys = secrets.token_urlsafe(32)


#  mcp structure will be ready 

