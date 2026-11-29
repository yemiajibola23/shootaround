import pytest
from pydantic import ValidationError
from models import CardIn, CardKind, Deck, CardSource
from tests.card_data import valid_card_data

def test_card_in_rejects_unknown_kind():
    data = {**valid_card_data(), "kind": "dunk"}
    with pytest.raises(ValidationError):
        CardIn(**data)


def test_card_in_accepts_valid_kind():
    card = CardIn(**valid_card_data())
    assert card.kind == CardKind.recall


def test_card_in_parses_deck_and_source():
    data = {**valid_card_data(), "source": "generated"}
    card = CardIn.model_validate(data)
    assert card.deck == Deck.ai_engineering
    assert card.source == "generated"


def test_card_in_rejects_unknown_deck():
    data = {**valid_card_data(), "deck": "Swift"}
    with pytest.raises(ValidationError):
        CardIn.model_validate(data)
