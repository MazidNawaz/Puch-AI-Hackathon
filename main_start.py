from fastapi import FastAPI, Request, Query, Header, HTTPException
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

AUTH_TOKEN = os.getenv("AUTH_TOKEN", "")
MOBILE_NUMBER = os.getenv("MOBILE_NUMBER", "")

app = FastAPI()

# Health check endpoint (GET)
@app.get("/mcp")
async def mcp_health_check():
    return {"status": "MCP endpoint is alive", "method": "GET"}

# Main MCP POST endpoint
@app.post("/mcp")
async def mcp_endpoint(
    request: Request,
    authorization: str = Header(None),
    mobile_number: str = Header(None),
    token: str = Query(None),
    mobile: str = Query(None)
):
    # Check authentication via either headers or query params
    auth_ok = (
        (authorization == AUTH_TOKEN and mobile_number == MOBILE_NUMBER) or
        (token == AUTH_TOKEN and mobile == MOBILE_NUMBER)
    )

    if not auth_ok:
        raise HTTPException(status_code=401, detail="Unauthorized")

    data = await request.json()
    return {"message": "Data received successfully", "data": data}
