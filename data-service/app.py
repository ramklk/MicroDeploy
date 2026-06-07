from fastapi import FastAPI
import logging

app = FastAPI()

logging.basicConfig(
    level=logging.INFO,
    format='{"time":"%(asctime)s","level":"%(levelname)s","message":"%(message)s"}'
)

logger = logging.getLogger("data-service")

@app.get("/health")
def health():
    return {
        "status":"ok",
        "service":"data-service"
    }

@app.get("/users")
def users():

    logger.info("Fetching users")

    return [
        {
            "id":1,
            "name":"Ram"
        },
        {
            "id":2,
            "name":"John"
        }
    ]