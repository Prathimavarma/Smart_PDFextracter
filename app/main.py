# app/main.py

from fastapi import FastAPI, Request, UploadFile, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil

from app.pdf_extracter import extract_text_with_page_numbers
from app.llm_answer import get_llm_answer  # Use the improved function

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

TEMP_PDF_PATH = "app/current.pdf"
pdf_text_cache = {"text": ""}

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("upload.html", {"request": request})

@app.post("/upload", response_class=HTMLResponse)
async def upload_pdf(request: Request, file: UploadFile):
    with open(TEMP_PDF_PATH, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pdf_text = extract_text_with_page_numbers(TEMP_PDF_PATH)
    pdf_text_cache["text"] = pdf_text

    return templates.TemplateResponse("question.html", {
        "request": request,
        "message": "✅ PDF uploaded successfully!"
    })

@app.post("/ask", response_class=HTMLResponse)
async def ask_question_route(request: Request, question: str = Form(...)):
    if not pdf_text_cache["text"]:
        return templates.TemplateResponse("upload.html", {
            "request": request,
            "error": "⚠️ Please upload a PDF first."
        })

    # Call the improved function
    answer = get_llm_answer(pdf_text_cache["text"], question)

    return templates.TemplateResponse("question.html", {
        "request": request,
        "question": question,
        "answer": answer
    })