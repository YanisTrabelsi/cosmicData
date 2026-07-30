from pydantic import BaseModel, Field
from datetime import datetime
from typing import Annotated, Any


class SpaceStation(BaseModel):
    station_id: Annotated[str, Field(min_length=3, max_length=10)]
    name: Annotated[str, Field(min_length=1, max_length=50)]
    crew_size: Annotated[int, Field(ge=1, le=20)]
    power_level: Annotated[float, Field(ge=0.0, le=100.0)]
    oxygen_level: Annotated[float, Field(ge=0.0, le=100.0)]
    last_maintenance: datetime
    is_operational: bool = True
    notes: Annotated[str, Field(max_length=200)] | None = None


def main() -> None:
    valid_data: dict[str, Any] = {
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2003-12-27",
        "is_operational": True,
        "notes": None
    }
    invalid_data: dict[str, Any] = {
        "station_id": 10,
        "name": "International Space Station",
        "crew_size": 30,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2003-12-27",
        "is_operational": True,
        "notes": None
    }
    station: SpaceStation = SpaceStation(**valid_data)
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print(f"Status: {'Operational' if station.is_operational else 'Offline'}")
    print("\n========================================")
    try:
        station = SpaceStation(**invalid_data)
    except ValueError as e:
        print(f"\033[31m{e}\033[0m")


if (__name__ == "__main__"):
    print("Space Station Data Validation")
    print("========================================\n")
    main()
