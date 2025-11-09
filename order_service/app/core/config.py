import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Order Microservice"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/orderdb")
    # Default to localhost for local development. In Docker compose this should be set
    # to the service name (for example: "http://user_service:8000") via the
    # USER_SERVICE_URL environment variable.
    USER_SERVICE_URL: str = os.getenv("USER_SERVICE_URL", "http://localhost:8000")

settings = Settings()
