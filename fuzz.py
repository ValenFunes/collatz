# fuzz.py
# Fuzzer para collatz.py
# Genera entradas semi-aleatorias basadas en semillas y evalúa resiliencia

import subprocess
import sys
import random

# ── Semillas base (plantilla del espacio de entrada válido) ───────────────
SEMILLAS_VALIDAS = [
    ("1", "1"),
    ("1", "10"),
    ("5", "20"),
    ("100", "200"),
]

# ── Mutaciones del fuzzer (entradas que deben ser rechazadas limpiamente) ──
CASOS_FUZZ = [
    # Strings no numéricos
    ("abc", "10"),
    ("1", "xyz"),
    ("uno", "diez"),
    ("3.5", "10"),
    ("1", "2.9"),

    # Valores límite y fuera de rango
    ("0", "10"),
    ("-1", "10"),
    ("1", "-5"),
    ("-100", "-1"),
    ("0", "0"),

    # Orden invertido
    ("10", "1"),
    ("100", "5"),

    # Valores extremos
    ("1", "999999"),
    ("999999", "1000000"),

    # Entradas vacías o raras
    ("", "10"),
    ("1", ""),
    ("", ""),
    (" ", "10"),
    ("None", "10"),
    ("True", "False"),

    # Desbordamiento
    ("1", "99999999999999999999"),
    ("-99999999999999999999", "1"),
]

def ejecutar(desde, hasta):
    """Ejecuta collatz.py con los argumentos dados y retorna (returncode, stdout, stderr)."""
    result = subprocess.run(
        [sys.executable, "collatz.py", desde, hasta],
        capture_output=True,
        text=True,
        timeout=10
    )
    return result.returncode, result.stdout, result.stderr

def main():
    print("=" * 60)
    print("FUZZER — Conjetura de Collatz")
    print("=" * 60)

    crashes = 0
    sobrevivieron = 0

    # Primero corremos las semillas válidas (deben funcionar)
    print("\n── Semillas válidas (deben ejecutarse correctamente) ──")
    for desde, hasta in SEMILLAS_VALIDAS:
        try:
            rc, out, err = ejecutar(desde, hasta)
            estado = "✅ OK" if rc == 0 else "❌ FALLO"
            print(f"  [{estado}] collatz.py {desde} {hasta} → exit={rc}")
        except subprocess.TimeoutExpired:
            print(f"  [⏱ TIMEOUT] collatz.py {desde} {hasta}")
            crashes += 1

    # Después corremos los casos fuzz (deben fallar con gracia, no crashear)
    print("\n── Casos fuzz (deben rechazarse limpiamente, exit=1) ──")
    for desde, hasta in CASOS_FUZZ:
        try:
            rc, out, err = ejecutar(desde, hasta)
            if rc == 0:
                # El programa aceptó una entrada inválida → problema
                print(f"  [⚠ SURVIVED] collatz.py '{desde}' '{hasta}' → aceptó entrada inválida!")
                sobrevivieron += 1
            else:
                print(f"  [✅ ZAPPED]   collatz.py '{desde}' '{hasta}' → rechazado limpiamente (exit={rc})")
        except subprocess.TimeoutExpired:
            print(f"  [⏱ TIMEOUT]  collatz.py '{desde}' '{hasta}' → posible loop infinito!")
            crashes += 1
        except Exception as e:
            print(f"  [💥 CRASH]    collatz.py '{desde}' '{hasta}' → {e}")
            crashes += 1

    # Resumen
    total = len(CASOS_FUZZ)
    zapped = total - sobrevivieron - crashes
    print("\n" + "=" * 60)
    print(f"RESUMEN FUZZING")
    print(f"  Total casos fuzz : {total}")
    print(f"  Zapped (✅)      : {zapped}")
    print(f"  Survived (⚠)    : {sobrevivieron}")
    print(f"  Crashes/Timeout  : {crashes}")
    print(f"  Score resiliencia: {zapped/total*100:.1f}%")
    print("=" * 60)

if __name__ == "__main__":
    main()