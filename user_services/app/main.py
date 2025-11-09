from fastapi import FastAPI
from app.api import routes_user
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Microservice")

app.include_router(routes_user.router, prefix="/api/v1", tags=["Users"])
