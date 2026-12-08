import pytest

from Poker import bewerte_hand, erstelle_kartenspiel, ist_strasse, pruefe_anzahl


def test_kartenspiel_hat_52_karten():
    spiel = erstelle_kartenspiel(["Herz", "Karo", "Pik", "Kreuz"],
                                 list(range(2, 15)))
    assert len(spiel) == 52


def test_strasse_mit_ass_als_eins():
    hand = [(14, "Herz"), (2, "Pik"), (3, "Karo"), (4, "Kreuz"), (5, "Herz")]
    assert ist_strasse(hand)


def test_bewerte_hand_full_house():
    hand = [(3, "Herz"), (3, "Pik"), (3, "Karo"), (8, "Kreuz"), (8, "Herz")]
    assert bewerte_hand(hand) == "Full House"


def test_pruefe_anzahl_wirft_fehler():
    with pytest.raises(ValueError):
        pruefe_anzahl(0)
