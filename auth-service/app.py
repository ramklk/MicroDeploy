from fastapi import FastAPI   #create api
from pydantic import BaseModel  #validate request data
import logging #store logs


app = FastAPI() # create web application

logging.basicConfig(
    level=logging.INFO,
    format='{"time":"%(asctime)s","level":"%(levelname)s","message":"%(message)s"}' #{"time":"2026-06-07", "level":"INFO", "message":"Login attempt Ram"}
)

logger = logging.getLogger("auth-service")


class LoginRequest(BaseModel):
    username: str
    password: str


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "auth-service"
    }


@app.post("/login")
def login(data: LoginRequest):

    logger.info(f"Login attempt {data.username}")

    return {
        "token": "f93d40adb7719ccd09182c673a0f09c61d939e5d7d106d28bb48373ded4fb03b"
    }