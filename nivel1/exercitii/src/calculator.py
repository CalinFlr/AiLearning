"""
Calculator simplu — folosit pentru practica Claude Code Basics.
"""

import math


def aduna(a: float, b: float) -> float:
    """Returneaza suma a doua numere."""
    return a + b


def scade(a: float, b: float) -> float:
    """Returneaza diferenta dintre doua numere (a - b)."""
    return a - b


def inmulteste(a: float, b: float) -> float:
    """Returneaza produsul a doua numere."""
    return a * b


def imparte(a: float, b: float) -> float:
    """Returneaza catul impartirii lui a la b. Ridica ValueError daca b este zero sau argumentele nu sunt numere."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Argumentele trebuie sa fie numere!")
    if b == 0:
        raise ValueError("Nu se poate imparti la zero!")
    return a / b


def putere(a: float, b: float) -> float:
    """Returneaza a ridicat la puterea b."""
    return a ** b


def modulo(a: float, b: float) -> float:
    """Returneaza restul impartirii lui a la b. Ridica ValueError daca b este zero."""
    if b == 0:
        raise ValueError("Nu se poate calcula modulo cu zero!")
    return a % b


def radical(a: float) -> float:
    """Returneaza radicalul patrat al lui a. Ridica ValueError daca a este negativ."""
    if a < 0:
        raise ValueError("Nu se poate calcula radicalul unui numar negativ!")
    return math.sqrt(a)


def calculeaza(operatie: str, a: float, b: float) -> float:
    """Executa operatia matematica specificata prin nume asupra argumentelor a si b."""
    operatii = {
        "aduna": aduna,
        "scade": scade,
        "inmulteste": inmulteste,
        "imparte": imparte,
        "putere": putere,
        "modulo": modulo,
    }
    if operatie not in operatii:
        raise ValueError(f"Operatie necunoscuta: {operatie}")
    return operatii[operatie](a, b)


if __name__ == "__main__":
    print("Calculator Demo")
    print(f"5 + 3 = {aduna(5, 3)}")
    print(f"10 - 4 = {scade(10, 4)}")
    print(f"6 * 7 = {inmulteste(6, 7)}")
    print(f"15 / 3 = {imparte(15, 3)}")
    print(f"2 ** 8 = {putere(2, 8)}")
    print(f"17 % 5 = {modulo(17, 5)}")
    print(f"sqrt(16) = {radical(16)}")
