from app.modules.stocks.router import stocks_router
from fastapi import FastAPI



app = FastAPI()

app.include_router(stocks_router)