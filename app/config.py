from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Fitness Class Booking API"
    DATABASE_URL: str = "sqlite:///./fitness.db"   
    JWT_SECRET_KEY: str = "supersecretkey"         
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"   
settings = Settings()
