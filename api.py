from fastapi import FastAPI
from scraper import fetch_page
from chatbot import ask_chatbot

app = FastAPI()

@app.get("/analyze")
def analyze(url: str):

    data = fetch_page(url)   # Playwright scraping

    response = ask_chatbot(data)  # send to AI

    return {
        "scraped_data": data,
        "ai_response": response
    }