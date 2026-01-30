from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def page1(request: Request):
    return templates.TemplateResponse("page1.html", {"request": request})


@app.get("/page2", response_class=HTMLResponse)
def page2(request: Request):
    return templates.TemplateResponse("page2.html", {"request": request})


@app.get("/page3", response_class=HTMLResponse)
def page3(request: Request):
    return templates.TemplateResponse("page3.html", {"request": request})
