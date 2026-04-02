import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from routes import router
#from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="MSISDN to IMEI",
    version="1.0.0"
    )

templates = Jinja2Templates(
    directory="myenv/templates")
#app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(router, prefix="/api")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        {"request": request},
        "CDR14_IMEI_API.html"
        )