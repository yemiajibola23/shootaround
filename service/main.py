from fastapi import FastAPI
from models import CardIn, CardOut
import itertools

app = FastAPI()
cards: list[CardOut] = []  # in-memory storage, shared by both routes
counter = itertools.count(1)

@app.post("/cards")
def create_card(card: CardIn) -> CardOut:
    # 1. Build a CardOut from card's fields plus the next id
    card_dict = {**card.model_dump(), "id": next(counter)}
    card_out = CardOut.model_validate(card_dict)
    # 2. Store it and return it
    cards.append(card_out)
    return card_out

@app.get("/cards")
def list_cards() -> list[CardOut]:
    return cards

