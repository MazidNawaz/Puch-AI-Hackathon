from fastapi import FastAPI, Request, Header, HTTPException
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

AUTH_TOKEN = os.getenv("AUTH_TOKEN", "")
MOBILE_NUMBER = os.getenv("MY_NUMBER", "")

app = FastAPI()

@app.post("/mcp")
async def mcp_endpoint(request: Request, authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")

    token = authorization.replace("Bearer ", "")
    if token != AUTH_TOKEN:
        raise HTTPException(status_code=401, detail="Unauthorized")

    # Return the mobile number (Puch AI expects just the phone number)
    return MOBILE_NUMBER

# This ensures the server runs when executing "python main_start.py"
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main_start:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8080))
    )
