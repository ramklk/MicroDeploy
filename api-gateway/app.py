from fastapi import FastAPI
import httpx

app = FastAPI()

AUTH_URL = "http://localhost:8001"
DATA_URL = "http://localhost:8002"


@app.get("/health")
def health():
    return {
        "status":"ok",
        "service":"api-gateway"
    }


@app.post("/auth")
async def auth():

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{AUTH_URL}/login",
            json={
                "username":"admin",
                "password":"123"
            }
        )

        return response.json()


@app.get("/data")
async def data():

    async with httpx.AsyncClient() as client:

        response = await client.get(
            f"{DATA_URL}/users"
        )

        return response.json()