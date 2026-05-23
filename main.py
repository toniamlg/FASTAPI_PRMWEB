from datetime import datetime
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def inicio(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"ano_actual": datetime.now().year},
    )

@app.get("/index", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"ano_actual": datetime.now().year},
    )


@app.get("/clases", response_class=HTMLResponse)
async def clases(request: Request):
    return templates.TemplateResponse(
        request=request, name="clases.html", context={"ano_actual": datetime.now().year},
    )


@app.get("/contacto", response_class=HTMLResponse)
async def contacto(request: Request):
    return templates.TemplateResponse(
        request=request, name="contacto.html", context={"ano_actual": datetime.now().year},
    )


@app.get("/acerca", response_class=HTMLResponse)
async def acerca(request: Request):
    return templates.TemplateResponse(
        request=request, name="acerca.html", context={"ano_actual": datetime.now().year},
    )



    