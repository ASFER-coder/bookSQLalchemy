from fastapi import FastAPI
import uvicorn
from api import book_api

app = FastAPI()
app.include_router(book_api.router)
uvicorn.run(app, port=8002)