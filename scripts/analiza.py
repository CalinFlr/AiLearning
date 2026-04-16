"""
Script de analiza date — folosit pentru practica cu Grep si Glob.
"""
import json


def incarca_date():
    with open("data/sample_data.json", "r", encoding="utf-8") as f:
        return json.load(f)


def produse_per_categorie(date):
    categorii = {}
    for produs in date["produse"]:
        cat = produs["categorie"]
        categorii.setdefault(cat, []).append(produs)
    return categorii


def top_clienti(date, n=3):
    return sorted(date["clienti"], key=lambda c: c["comenzi"], reverse=True)[:n]


def pret_mediu(date):
    preturi = [p["pret"] for p in date["produse"]]
    return sum(preturi) / len(preturi)


if __name__ == "__main__":
    date = incarca_date()

    print("=== Produse per categorie ===")
    for cat, produse in produse_per_categorie(date).items():
        print(f"  {cat}: {len(produse)} produse")

    print("\n=== Top clienti ===")
    for client in top_clienti(date):
        print(f"  {client['nume']} — {client['comenzi']} comenzi")

    print(f"\n=== Pret mediu: {pret_mediu(date):.2f} RON ===")
