# FastAPI Multi Page Navigation Example

This project is a **very simple FastAPI example** that demonstrates how to navigate between **multiple pages using buttons**.

It is designed for beginners who want to understand:
- How FastAPI serves HTML pages
- How routing works
- How to switch between pages without JavaScript

---

## 🚀 What is FastAPI?

**FastAPI** is a modern, fast (high-performance) web framework for building APIs with Python.

Key features:
- Very fast (built on Starlette & Pydantic)
- Easy to learn and use
- Automatic API documentation
- Supports both API and HTML-based applications

Although FastAPI is mostly known for APIs, it can also serve **HTML pages** using template engines like **Jinja2**.

---

## 📁 Project Structure
```
project/
├─ main.py
└─ templates/
  ├─ page1.html
  ├─ page2.html
  └─ page3.html
```

---

## 🧠 How It Works

- Each page is a separate **endpoint**
- FastAPI renders HTML files using **Jinja2Templates**
- Page transitions are done with simple HTML buttons (`<a>` tags)
- No JavaScript or frontend framework is used

---

## 🧩 main.py

```python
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

```
▶️ Run the Project
1. Install dependencies
```
pip install fastapi uvicorn
```
2. Start the server
```
uvicorn main:app --reload
```
3. Open in browser
```
http://127.0.0.1:8000
```
🎯 Purpose of This Project
This project is meant to:

Show basic page routing in FastAPI

Help beginners understand how backend-driven pages work

Provide a clean starting point for bigger FastAPI projects

📌 Notes
This is not a frontend-heavy project

No database or authentication is included

Can be extended with:

Forms (POST requests)

User login systems

Dashboard-style pages

Tailwind or CSS frameworks
