import uvicorn
from MyAPI.main import app

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",   # For ALL IP access USE 0.0.0.0
        port=8000,
        reload=False       # In Production False
    )
