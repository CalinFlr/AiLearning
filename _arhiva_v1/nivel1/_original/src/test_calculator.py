"""
Teste pentru calculator.py
Ruleaza cu: python test_calculator.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from calculator import aduna, scade, inmulteste, imparte, calculeaza

def test_aduna():
    assert aduna(2, 3) == 5
    assert aduna(-1, 1) == 0
    assert aduna(0, 0) == 0
    print("  [OK] aduna")

def test_scade():
    assert scade(10, 3) == 7
    assert scade(0, 5) == -5
    print("  [OK] scade")

def test_inmulteste():
    assert inmulteste(3, 4) == 12
    assert inmulteste(-2, 5) == -10
    assert inmulteste(0, 100) == 0
    print("  [OK] inmulteste")

def test_imparte():
    assert imparte(10, 2) == 5.0
    assert imparte(7, 2) == 3.5
    print("  [OK] imparte")

def test_imparte_la_zero():
    try:
        imparte(5, 0)
        assert False, "Trebuia sa arunce ValueError"
    except ValueError:
        pass
    print("  [OK] imparte la zero")

def test_calculeaza():
    assert calculeaza("aduna", 1, 2) == 3
    assert calculeaza("scade", 5, 3) == 2
    print("  [OK] calculeaza")

def ruleaza_toate():
    teste = [
        test_aduna,
        test_scade,
        test_inmulteste,
        test_imparte,
        test_imparte_la_zero,
        test_calculeaza,
    ]
    erori = []
    print(f"Rulez {len(teste)} teste...")
    for test in teste:
        try:
            test()
        except Exception as e:
            erori.append(f"  [FAIL] {test.__name__}: {e}")
            print(f"  [FAIL] {test.__name__}: {e}")

    if erori:
        print(f"\nREZULTAT: {len(erori)} teste picate!")
        sys.exit(1)
    else:
        print(f"\nREZULTAT: Toate testele au trecut!")
        sys.exit(0)

if __name__ == "__main__":
    ruleaza_toate()
