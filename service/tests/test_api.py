import pytest
from fastapi.testclient import TestClient
import itertools

from main import app, cards
import main
from tests.card_data import valid_card_data

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_cards():
    main.counter = itertools.count(1)
    cards.clear()   # runs before each test

def test_post_card_returns_the_card():
    r = client.post("/cards", json=valid_card_data())
    assert r.status_code == 200
    assert r.json() == {**valid_card_data(), "id":1}


def test_get_cards_returns_posted_cards():
    client.post("/cards", json=valid_card_data())

    res = client.get("/cards")
    assert res.status_code == 200
    assert res.json() == [{**valid_card_data(), "id": 1}]


def test_post_card_assigns_unique_ids():
    r1 = client.post("/cards", json=valid_card_data())
    r2 = client.post("/cards", json=valid_card_data())

    r1_body = r1.json()
    r2_body = r2.json()

    assert "id" in r1_body
    assert "id" in r2_body
    assert r1_body["id"] != r2_body["id"]


def test_get_card_by_id_returns_the_card():
    client.post("/cards", json=valid_card_data())

    res = client.get('/cards/1')

    assert res.status_code == 200
    assert "id" in res.json()
    assert res.json() == {**valid_card_data(), "id": 1}

def test_get_card_by_id_returns_404_when_missing():
    res = client.get('/cards/99')

    assert res.status_code == 404
    assert res.json()["detail"] == "Card not found"