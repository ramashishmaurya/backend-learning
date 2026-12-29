from fastapi import FastAPI

from database import AsyncSessionLocal, get_db
from fastapi import FastAPI , Depends , HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import engine, Base, get_db
from models import User

from sqlalchemy.ext.asyncio  import (
    create_async_engine , 
    async_sessionmaker , 
    AsyncSession
)

from pydantic import  EmailStr , BaseModel

from schema import UserCreate, UserResponse

app = FastAPI()



mcp = app.mcp()

weather_data = {
    "mumbai": {
        "temperature": 30,
        "condition": "Sunny"
    },
    "delhi": {
        "temperature": 25,
        "condition": "Cloudy"
    },
}


@mcp.tool
def get_weather(city: str) -> dict:
    """Get weather information for a city."""

    city = city.lower()

    return weather_data.get(
        city,
        {"error": "City not found"}
    )


@mcp.tool
def convert_temperature(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""

    return (celsius * 9 / 5) + 32


@app.get("/")
def home():
    return {"message": "Weather MCP server is running"}

@mcp.tool
def multiplicationtools():
    return ' table is being printing '



#  --------->>>>>>>>>>>>>>Get USerinformation from the database --------------->>>>>>>>>>>>>>

@mcp.tool()
async def getdatafromdatabase() -> list[dict]:
    """Get all users from database."""

    async with AsyncSessionLocal() as db:

        result = await db.execute(
            select(User)
        )

        users = result.scalars().all()

        return [
            {
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
            for user in users
        ]

    


from fastmcp.dependencies import Depends as MCPDepends




