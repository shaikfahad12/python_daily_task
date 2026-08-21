from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, EmailStr

app = FastAPI(title="Skill Patashala", version="1.0.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

COURSES = [
    {"slug":"ai-data-analysis","title":"AI for Data Analysis Mastery","level":"Mastery","duration":"7 Hours","lessons":27,"price":1999,"mrp":4500,"tag":"Hinglish","category":"Data Analytics"},
    {"slug":"power-query","title":"Power Query Mastery","level":"Mastery","duration":"8.4 Hours","lessons":32,"price":1999,"mrp":3500,"tag":"Hinglish","category":"Excel"},
    {"slug":"excel-mastery","title":"Excel Mastery","level":"Mastery","duration":"13 Hours","lessons":53,"price":2399,"mrp":4500,"tag":"Hinglish","category":"Productivity"},
    {"slug":"power-bi","title":"Power BI Mastery","level":"Mastery","duration":"13 Hours","lessons":74,"price":2399,"mrp":4500,"tag":"Hinglish","category":"Business Intelligence"},
    {"slug":"sql-mastery","title":"SQL Mastery","level":"Mastery","duration":"8 Hours","lessons":47,"price":2399,"mrp":4500,"tag":"Hinglish","category":"Databases"},
    {"slug":"python-mastery","title":"Python Mastery","level":"Mastery","duration":"14 Hours","lessons":50,"price":2399,"mrp":4500,"tag":"Hinglish","category":"Programming"},
]

WEBINARS = [
    {"title":"Data Career Roadmap", "date":"Every Saturday", "seat":"Free"},
    {"title":"Power BI Portfolio Clinic", "date":"Monthly", "seat":"Free"},
    {"title":"AI Tools for Analysts", "date":"Bi-weekly", "seat":"Free"},
]

class Lead(BaseModel):
    name: str
    email: EmailStr
    interest: str = "Data Analytics"

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {"courses": COURSES, "webinars": WEBINARS})

@app.get("/api/courses")
def list_courses():
    return {"courses": COURSES}

@app.get("/api/webinars")
def list_webinars():
    return {"webinars": WEBINARS}

@app.post("/api/leads", status_code=201)
def create_lead(lead: Lead):
    return {"message": "Thank you for joining Skill Patashala updates!", "lead": lead}
