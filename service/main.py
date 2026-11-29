from fastapi import FastAPI
from models import CardIn

app = FastAPI()
cards: list[CardIn] = []  # in-memory storage, shared by both routes

@app.post("/cards")
def create_card(card: CardIn) -> CardIn:
    cards.append(card)
    return card

@app.get("/cards")
def list_cards() -> list[CardIn]:
    return cards

