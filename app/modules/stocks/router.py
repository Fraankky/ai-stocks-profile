import json
from app.modules.stocks.prompt import SYSTEM_PROMPT
from app.utils.openai import client
from fastapi.templating import Jinja2Templates
from fastapi import APIRouter, Request, Form, HTTPException


stocks_router = APIRouter(prefix="/stocks", tags=["stocks"])
templates = Jinja2Templates(directory="templates")


@stocks_router.get("/")
def get_stocks(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@stocks_router.post("/")
def create_stock(request: Request, topic= Form(None)):
    
    res= client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": topic}
        ],
        extra_body={"reasoning": {"enabled": True}}
    )
    
    result = res.choices[0].message.content
    
    if result is None:
        raise HTTPException(status_code=500, detail="No content in API response")
    
    data_result = json.loads(result)   
    
    return templates.TemplateResponse("stocks.html", {"request": request, "stocks": data_result})