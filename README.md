# PIE (PDF Information Extractor) - AI Q&A System with Voice Recognition

An AI-powered chatbot that answers questions from PDF documents using LLaMA3 and supports hands-free voice interaction.

## Features

- 📄 Upload PDFs and ask questions based on the content
- 🧠 Uses LLaMA3 (via Ollama) for intelligent responses
- 🎤 Voice recognition for hands-free query input
- 🌐 FastAPI backend with simple web interface

## project stucture
PIE-AI-QA-Voice/
├── app/
│   ├── pdf_extracter.py     
│   ├── llm_answer.py       
│   ├── voice_input.py        
│   └── main.py                 
├── uploads/                  
├── requirements.txt         
├── README.md                
├── .gitignore 
### 1. Install Dependencies

```bash
pip install -r requirements.txt
