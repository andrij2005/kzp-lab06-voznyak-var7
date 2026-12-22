# kzp-lab06-voznyak-var7

## Лабораторна робота №6

ЛР6 є окремим Python-пакетом для варіанта №7 («Автопарк і поїздки»). Він читає CSV через
`csv.DictReader`, перетворює числові поля й дату на типізовані значення, відбирає
поїздки з кілометражем понад 100 км, сумує кілометри за автомобілем, знаходить
унікальних водіїв і записує детермінований текстовий звіт.

Структура Python-коду:

```text
src/kzp_lab06/
├── errors.py
├── loader.py
├── analysis.py
├── reporting.py
└── cli.py
tests/
data/trips.csv
reports/
```

### Локальний запуск

Потрібен Python 3.11 або новіший:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m kzp_lab06.cli data\trips.csv reports\trip-report.txt
```

Перевірка і пакетування:

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
.\.venv\Scripts\python.exe -m build
```

Приклад перевірки wheel у окремому середовищі:

```powershell
python -m venv .venv-wheel
.\.venv-wheel\Scripts\python.exe -m pip install --no-deps dist\<wheel-файл>.whl
.\.venv-wheel\Scripts\python.exe -m kzp_lab06.cli data\trips.csv reports\wheel-report.txt
```

---

## Лабораторна робота №7

ЛР7 розширює проєкт об'єктно-орієнтованою моделлю для варіанта №7 («Автопарк і поїздки»). Замість словників використовуються типізовані класи `Trip`, `PassengerTrip` і `CargoTrip` із валідацією полів, властивостями (`@property`) та магічними методами.

Структура Python-коду ЛР7:

```text
src/kzp_lab07/
├── __init__.py
├── errors.py
├── models.py
├── loader.py
├── analysis.py
├── reporting.py
└── cli.py
tests/
data/trips-lab07.csv
```

### Локальний запуск ЛР7

```powershell
.\.venv\Scripts\python.exe -m kzp_lab07.cli --version
.\.venv\Scripts\python.exe -m kzp_lab07.cli data\trips-lab07.csv reports\trip-report-lab07.txt
```

Перевірка:

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
```
