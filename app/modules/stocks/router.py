from starlette.status import HTTP_500_INTERNAL_SERVER_ERROR, HTTP_400_BAD_REQUEST
from app.modules.stocks.prompt import SYSTEM_PROMPT
from app.utils.openai import client
from fastapi.templating import Jinja2Templates
from fastapi import APIRouter, Request, Form, HTTPException
from pydantic import BaseModel, Field


stocks_router = APIRouter(prefix="/stocks", tags=["stocks"])
templates = Jinja2Templates(directory="templates")

class StockProfile(BaseModel):
    emiten_code: str = Field(..., pattern=r"^[A-Z]{4}$", description="Kode emiten saham, harus 4 huruf kapital")
    company_name: str = Field(..., description="Nama lengkap perusahaan, harus mencakup 'PT' dan 'Tbk' jika applicable")
    sector: str = Field(..., description="Sektor industri perusahaan")
    sub_sector: str = Field(..., description="Sub-sektor industri perusahaan")
    market_cap_category: str = Field(..., description="Kategori kapitalisasi pasar: BLUE CHIP, MID CAP, atau SMALL CAP")
    pemilik: str = Field(..., description="Nama pemilik utama perusahaan, bisa individu atau institusi")
    main_business: str = Field(..., description="Deskripsi singkat tentang bisnis utama perusahaan")
    key_strengths: list[str] = Field(..., max_items=3, description="Daftar maksimal 3 kekuatan utama perusahaan, singkat dan padat")
    recent_developments: list[str] = Field(..., max_items=2, description="Daftar maksimal 2 perkembangan terkini perusahaan, bisa berupa inisiatif bisnis atau faktor fundamental terkini")
    investment_insight: str = Field(..., max_length=200, description="Insight investasi maksimal 2 kalimat, fokus pada profil fundamental dan pemilik perusahaan")


@stocks_router.get("/")
def get_stocks(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@stocks_router.post("/")
async def create_stock(request: Request, topic= Form(None)):
    try:
        res= client.chat.completions.parse(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": topic}
            ],
            extra_body={"reasoning": {"enabled": True}},
            response_format=StockProfile
        )
        
    except Exception as e:
        raise HTTPException(status_code=HTTP_400_BAD_REQUEST, detail=str(e))
    
    result = res.choices[0].message.parsed
    
    if not result:
        raise HTTPException(status_code=HTTP_500_INTERNAL_SERVER_ERROR, detail="Gagal memproses data dari OpenAI")
    
    return templates.TemplateResponse("stocks.html", {"request": request, "stocks": result})