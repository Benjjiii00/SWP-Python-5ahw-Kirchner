import random

# Typ-Aliase: das sind keine Variablen, sondern nur Namen für Typen (für die Hints)
Karte = tuple[int, str]    # z.B. (14, "Pik")
Hand = list[Karte]         # z.B. 5 Karten


def erstelle_kartenspiel(farben: list[str], werte: list[int]) -> list[Karte]:
    # Erstellt alle Karten (z.B. 4 Farben x 13 Werte = 52 Karten)
    return [(wert, farbe) for farbe in farben for wert in werte]


def ziehe_hand(kartenspiel: list[Karte], anzahl_karten: int) -> Hand:
    # Zieht verschiedene Karten zufällig (keine Karte doppelt)
    return random.sample(kartenspiel, anzahl_karten)


def hole_werte(hand: Hand) -> list[int]:
    # Gibt die Kartenwerte sortiert zurück, z.B. [3, 5, 5, 9, 14]
    return sorted(karte[0] for karte in hand)


def zaehle_gleiche(hand: Hand) -> list[int]:
    # Zählt, wie oft jeder Wert vorkommt (absteigend). Paar: [2, 1, 1, 1]
    anzahl: dict[int, int] = {}
    for wert in hole_werte(hand):
        anzahl[wert] = anzahl.get(wert, 0) + 1   # 0, falls der Wert neu ist
    return sorted(anzahl.values(), reverse=True)


def ist_paar(hand: Hand) -> bool:
    return zaehle_gleiche(hand) == [2, 1, 1, 1]


def ist_zwei_paare(hand: Hand) -> bool:
    return zaehle_gleiche(hand) == [2, 2, 1]


def ist_drilling(hand: Hand) -> bool:
    return zaehle_gleiche(hand) == [3, 1, 1]


def ist_full_house(hand: Hand) -> bool:
    return zaehle_gleiche(hand) == [3, 2]


def ist_poker(hand: Hand) -> bool:
    return zaehle_gleiche(hand) == [4, 1]


def ist_flush(hand: Hand) -> bool:
    farben = {karte[1] for karte in hand}   # set: jede Farbe nur einmal
    return len(farben) == 1


def ist_strasse(hand: Hand) -> bool:
    werte = hole_werte(hand)
    if werte == [2, 3, 4, 5, 14]:            # Ass als 1: A-2-3-4-5
        return True
    # len(werte) statt fixer 5 -> funktioniert für jede Handgröße
    return werte == list(range(werte[0], werte[0] + len(werte)))


def ist_royal(hand: Hand) -> bool:
    return hole_werte(hand) == [10, 11, 12, 13, 14]


def bewerte_hand(hand: Hand) -> str:
    if ist_flush(hand) and ist_royal(hand):
        return "Royal Flush"
    if ist_flush(hand) and ist_strasse(hand):
        return "Straight Flush"
    if ist_poker(hand):
        return "Poker"
    if ist_full_house(hand):
        return "Full House"
    if ist_flush(hand):
        return "Flush"
    if ist_strasse(hand):
        return "Strasse"
    if ist_drilling(hand):
        return "Drilling"
    if ist_zwei_paare(hand):
        return "Zwei Paare"
    if ist_paar(hand):
        return "Paar"
    return "Hohe Karte"


def pruefe_anzahl(anzahl: int) -> int:
    # Wirft einen Fehler, wenn die Anzahl nicht sinnvoll ist
    if anzahl <= 0:
        raise ValueError("Die Anzahl der Spiele muss größer als 0 sein.")
    return anzahl


def simuliere(anzahl_spiele: int, kartenspiel: list[Karte],
              anzahl_karten: int, kombinationen: list[str]) -> dict[str, int]:
    ergebnis = {name: 0 for name in kombinationen}   # dict comprehension
    for _ in range(anzahl_spiele):
        name = bewerte_hand(ziehe_hand(kartenspiel, anzahl_karten))
        ergebnis[name] += 1
    return ergebnis


def berechne_prozent(anzahl: int, gesamt: int) -> float:
    return anzahl / gesamt * 100


def zeige_ergebnis(ergebnis: dict[str, int], gesamt: int,
                   echte_prozent: dict[str, float]) -> None:
    print(f"{'Kombination':<16}{'Anzahl':>8}{'Simuliert %':>14}"
          f"{'Echt %':>10}  Vergleich")
    for name, anzahl in ergebnis.items():
        prozent = berechne_prozent(anzahl, gesamt)
        echt = echte_prozent[name]
        # Ternärer Operator mit Tuple: (Wert wenn False, Wert wenn True)[Bedingung]
        vergleich = ("zu selten", "zu oft")[prozent > echt]
        print(f"{name:<16}{anzahl:>8}{prozent:>14.2f}{echt:>10.2f}  {vergleich}")


def main() -> None:
    # Alle Fixwerte stehen nur hier in main()
    farben = ["Herz", "Karo", "Pik", "Kreuz"]
    werte = list(range(2, 15))        # 2 bis 14 (11=Bube ... 14=Ass)
    anzahl_karten = 5
    echte_prozent = {                 # echte Wahrscheinlichkeiten in %
        "Royal Flush": 0.000154,
        "Straight Flush": 0.001385,
        "Poker": 0.0240,
        "Full House": 0.1441,
        "Flush": 0.1965,
        "Strasse": 0.3925,
        "Drilling": 2.1128,
        "Zwei Paare": 4.7539,
        "Paar": 42.2569,
        "Hohe Karte": 50.1177,
    }

    try:
        eingabe = input("Wie viele Spiele sollen simuliert werden? ")
        anzahl_spiele = pruefe_anzahl(int(eingabe))   # int("abc") -> ValueError
    except ValueError as fehler:
        print(f"Ungültige Eingabe: {fehler}")
    except KeyboardInterrupt:
        print("\nAbgebrochen mit Strg+C.")
    else:
        # läuft nur, wenn im try KEIN Fehler passiert ist
        kartenspiel = erstelle_kartenspiel(farben, werte)
        ergebnis = simuliere(anzahl_spiele, kartenspiel, anzahl_karten,
                             list(echte_prozent))
        zeige_ergebnis(ergebnis, anzahl_spiele, echte_prozent)
    finally:
        # läuft IMMER
        print("Programm beendet.")


if __name__ == "__main__":
    main()
