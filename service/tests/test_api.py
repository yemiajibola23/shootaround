import pytest
from fastapi.testclient import TestClient

from main import app, cards
from tests.card_data import valid_card_data

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_cards():
    cards.clear()   # runs before each test

def test_post_card_returns_the_card():
    r = client.post("/cards", json=valid_card_data())
    assert r.status_code == 200
    assert r.json() == valid_card_data()


def test_get_cards_returns_posted_cards():
    client.post("/cards", json=valid_card_data())

    res = client.get("/cards")
    assert res.status_code == 200
    assert res.json() == [valid_card_data()]
