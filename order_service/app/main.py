from fastapi import FastAPI
from app.api import routes_order
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Order Microservice")

app.include_router(routes_order.router, prefix="/api/v1", tags=["Orders"])
