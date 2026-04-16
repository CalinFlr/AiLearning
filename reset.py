"""
Reset script — restaureaza exercitiile la starea initiala.

Folosire:
  python reset.py 1       # reseteaza nivel 1
  python reset.py 2       # reseteaza nivel 2
  python reset.py all     # reseteaza toate nivelurile
"""
import sys
import shutil
import os


def reset_nivel(nivel):
    base = os.path.dirname(os.path.abspath(__file__))
    original = os.path.join(base, f"nivel{nivel}", "_original")
    exercitii = os.path.join(base, f"nivel{nivel}", "exercitii")

    if not os.path.exists(original):
        print(f"[EROARE] Nu exista _original pentru nivel{nivel}")
        return False

    # Copiaza fisierele individual (evita problema cu directoare blocate pe Windows)
    for root, dirs, files in os.walk(original):
        rel_path = os.path.relpath(root, original)
        dest_dir = os.path.join(exercitii, rel_path) if rel_path != "." else exercitii
        os.makedirs(dest_dir, exist_ok=True)
        for file in files:
            src = os.path.join(root, file)
            dst = os.path.join(dest_dir, file)
            shutil.copy2(src, dst)

    print(f"[OK] Nivel {nivel} resetat cu succes!")
    return True


def main():
    if len(sys.argv) < 2:
        print("Folosire: python reset.py <nivel|all>")
        print("  python reset.py 1     # reseteaza nivel 1")
        print("  python reset.py all   # reseteaza toate nivelurile")
        sys.exit(1)

    arg = sys.argv[1]

    if arg == "all":
        base = os.path.dirname(os.path.abspath(__file__))
        niveluri = [
            d.replace("nivel", "")
            for d in os.listdir(base)
            if d.startswith("nivel") and os.path.isdir(os.path.join(base, d))
        ]
        for n in sorted(niveluri):
            reset_nivel(n)
    else:
        reset_nivel(arg)


if __name__ == "__main__":
    main()
