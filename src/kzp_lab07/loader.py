import csv
from datetime import date
from math import isfinite
from pathlib import Path

from .errors import DataError
from .models import CargoTrip, PassengerTrip, Trip

REQUIRED_FIELDS = (
    "vehicle",
    "driver",
    "date",
    "kilometers",
    "fuel_liters",
    "type",
    "extra_value",
)


def load_trips(path: Path) -> list[Trip]:
    """Read the Lab 7 CSV and create validated trip objects."""
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source)
            if reader.fieldnames is None:
                raise DataError("CSV заголовок відсутній")

            headers = [field.strip() for field in reader.fieldnames]
            if len(headers) != len(REQUIRED_FIELDS) or set(headers) != set(REQUIRED_FIELDS):
                missing = sorted(set(REQUIRED_FIELDS) - set(headers))
                extra = sorted(set(headers) - set(REQUIRED_FIELDS))
                details = []
                if missing:
                    details.append(f"відсутні поля: {', '.join(missing)}")
                if extra:
                    details.append(f"невідомі поля: {', '.join(extra)}")
                if not details:
                    details.append("заголовки мають повтори")
                raise DataError(f"Некоректний заголовок CSV: {'; '.join(details)}")
            reader.fieldnames = headers

            trips: list[Trip] = []
            for row_number, row in enumerate(reader, start=2):
                if None in row or any(value is None for value in row.values()):
                    raise DataError(f"Рядок {row_number}: неправильна кількість полів")

                vehicle = row["vehicle"].strip()
                if not vehicle:
                    raise DataError(f"Рядок {row_number}: поле vehicle порожнє")

                driver = row["driver"].strip()
                if not driver:
                    raise DataError(f"Рядок {row_number}: поле driver порожнє")

                date_text = row["date"].strip()
                try:
                    trip_date = date.fromisoformat(date_text)
                    if trip_date.isoformat() != date_text:
                        raise ValueError("Дата має бути у форматі YYYY-MM-DD")
                except ValueError as error:
                    raise DataError(
                        f"Рядок {row_number}: некоректне поле date ({date_text!r})"
                    ) from error

                try:
                    kilometers = float(row["kilometers"])
                    if not isfinite(kilometers):
                        raise ValueError("Число має бути скінченним")
                except ValueError as error:
                    raise DataError(
                        f"Рядок {row_number}: некоректне поле kilometers ({row['kilometers']!r})"
                    ) from error

                try:
                    fuel_liters = float(row["fuel_liters"])
                    if not isfinite(fuel_liters):
                        raise ValueError("Число має бути скінченним")
                except ValueError as error:
                    raise DataError(
                        f"Рядок {row_number}: некоректне поле fuel_liters ({row['fuel_liters']!r})"
                    ) from error

                trip_type = row["type"].strip().upper()
                extra_value = row["extra_value"].strip()
                if not extra_value:
                    raise DataError(f"Рядок {row_number}: поле extra_value порожнє")

                if trip_type == "PASSENGER":
                    try:
                        trip: Trip = PassengerTrip(
                            vehicle,
                            driver,
                            trip_date,
                            kilometers,
                            fuel_liters,
                            int(extra_value),
                        )
                    except ValueError as error:
                        raise DataError(
                            f"Рядок {row_number}: некоректне поле extra_value ({error})"
                        ) from error
                elif trip_type == "CARGO":
                    try:
                        trip = CargoTrip(
                            vehicle,
                            driver,
                            trip_date,
                            kilometers,
                            fuel_liters,
                            float(extra_value),
                        )
                    except ValueError as error:
                        raise DataError(
                            f"Рядок {row_number}: некоректне поле extra_value ({error})"
                        ) from error
                else:
                    raise DataError(f"Рядок {row_number}: невідомий тип поїздки {trip_type!r}")
                trips.append(trip)
            return trips
    except OSError as error:
        raise DataError(f"Не вдалося прочитати файл: {path}") from error
    except csv.Error as error:
        raise DataError(f"Некоректний CSV-файл: {path}") from error
