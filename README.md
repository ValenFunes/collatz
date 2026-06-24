# Conjetura de Collatz

Implementación de la evaluación de la [Conjetura de Collatz](https://geomaths.co.uk/2024/06/23/collatz-conjecture/) para un segmento de números enteros positivos, con un marco de pruebas basado en **test por mutación** usando `pytest-gremlins`.

---

## ¿Qué es la Conjetura de Collatz?

Para cualquier entero positivo `n`:
- Si `n` es **par** → `n = n / 2`
- Si `n` es **impar** → `n = n * 3 + 1`

Se repite el proceso hasta llegar a `1`. La conjetura afirma que **siempre se llega a 1**, para cualquier valor de `n`.

---

## Estructura del proyecto

```
collatz/
├── collatz.py          ← lógica principal + validación de argumentos
├── test_collatz.py     ← suite de pruebas (funcionales + borde + mutación)
├── pyproject.toml      ← configuración de pytest-gremlins
├── requirements.txt    ← dependencias del proyecto
└── README.md
```

---

## Instalación

```bash
pip install -r requirements.txt
```

---

## Uso

El programa recibe dos argumentos por línea de comandos: `desde` y `hasta`.

```bash
python collatz.py <desde> <hasta>
```

**Ejemplo:**

```bash
python collatz.py 1 10
```

**Salida esperada:**

```
n=   1 | pasos=   0 | secuencia: [1]
n=   2 | pasos=   1 | secuencia: [2, 1]
n=   3 | pasos=   7 | secuencia: [3, 10, 5, 16, 8, 4, 2, 1]
...
```

### Validaciones de entrada

El programa es resiliente a entradas inválidas:

| Caso inválido | Mensaje de error |
|---|---|
| Sin argumentos o argumentos de más | `Uso: python collatz.py <desde> <hasta>` |
| Argumentos no numéricos | `Error: ambos argumentos deben ser números enteros.` |
| `desde` o `hasta` <= 0 | `Error de validación: ...` |
| `desde` > `hasta` | `Error de validación: 'desde' no puede ser mayor que 'hasta'` |

---

## Pruebas

### Correr la suite de tests

```bash
python -m pytest test_collatz.py -v
```

### Correr con test por mutación (gremlins)

```bash
python -m pytest --gremlins -v
```

El reporte de mutación indica para cada mutante generado:
- **Zapped** ✅ → el test lo detectó (mutante muerto)
- **Survived** ❌ → el test no lo detectó (suite débil en ese punto)

El **Mutation Score** se calcula como:

```
MS = mutantes_muertos / (total_mutantes - equivalentes)
```

Un MS cercano a 1.0 indica una suite de pruebas robusta.

---

## Tecnologías

- Python 3.12
- pytest
- pytest-gremlins
- hypothesis *(opcional, para pruebas basadas en propiedades)*

---

## Materia

Calidad de Software — Ingeniería en Informática — U.FASTA  
Dr. Pedro E. Colla (2025)
