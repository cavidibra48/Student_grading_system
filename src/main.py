from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
app = FastAPI()
app.mount("/static", StaticFiles(directory="../static"), name="static")
posts : list[dict] = [{
    "name": "Boku",
    "email": "baku@shi", },
    {
        "name": "Oishi",
        "email": "shiro@deme",
    },]
templates = Jinja2Templates(directory="../templates")
@app.get("/", include_in_schema=False)
def main(request: Request):
    return templates.TemplateResponse(request, "index.html", {"posts": posts})

