from enum import Enum
from pydantic import BaseModel, Field, model_validator
from typing import Annotated, Any, Self
from datetime import datetime


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: Annotated[str, Field(min_length=3, max_length=10)]
    name: Annotated[str, Field(min_length=2, max_length=50)]
    rank: Rank
    age: Annotated[int, Field(ge=18, le=80)]
    specialization: Annotated[str, Field(min_length=3, max_length=30)]
    years_experience: Annotated[int, Field(ge=0, le=50)]
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: Annotated[str, Field(min_length=5, max_length=15)]
    mission_name: Annotated[str, Field(min_length=3, max_length=100)]
    destination: Annotated[str, Field(min_length=3, max_length=50)]
    launch_date: datetime
    duration_days: Annotated[int, Field(ge=1, le=3650)]
    crew: Annotated[list[CrewMember], Field(min_length=1, max_length=12)]
    mission_status: str = "planned"
    budget_millions: Annotated[float, Field(ge=1.0, le=10000.0)]

    @model_validator(mode='after')
    def validation(self) -> Self:
        if (self.mission_id[0] != "M"):
            raise ValueError('Mission ID must start with "M"')
        if not any(member.rank in [Rank.CAPTAIN, Rank.COMMANDER]
                   for member in self.crew):
            raise ValueError("Crew must have at least one Commander/Captain")
        if (self.duration_days > 365):
            x = 0
            for member in self.crew:
                if (member.years_experience >= 5):
                    x += 1
            if (x < len(self.crew)//2):
                raise ValueError("Long missions (> 365 days) need "
                                 "50% experienced crew (5+ years)")
        if (not all(member.is_active for member in self.crew)):
            raise ValueError("All crew members must be active")
        return (self)


def main() -> None:
    valid_data: dict[str, Any] = {
        "mission_id": "M2026MARS1",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2027-03-15T08:00:00",
        "duration_days": 900,
        "crew": [
            {
                "member_id": "C001",
                "name": "Sarah Connor",
                "rank": Rank.CAPTAIN,
                "age": 42,
                "specialization": "Command",
                "years_experience": 12,
                "is_active": True,
            },
            {
                "member_id": "C002",
                "name": "John Smith",
                "rank": Rank.LIEUTENANT,
                "age": 36,
                "specialization": "Navigation",
                "years_experience": 7,
                "is_active": True,
            },
            {
                "member_id": "C003",
                "name": "Alice Johnson",
                "rank": Rank.OFFICER,
                "age": 29,
                "specialization": "Engineering",
                "years_experience": 3,
                "is_active": True,
            },
            {
                "member_id": "C004",
                "name": "Bob Lee",
                "rank": Rank.CADET,
                "age": 24,
                "specialization": "Science",
                "years_experience": 5,
                "is_active": True,
            },
        ],
        "mission_status": "planned",
        "budget_millions": 2500.0,
    }

    invalid_data: dict[str, Any] = {
        "mission_id": "M2026FAIL1",
        "mission_name": "Deep Space Survey",
        "destination": "Europa",
        "launch_date": "2027-06-01T10:00:00",
        "duration_days": 800,
        "crew": [
            {
                "member_id": "C101",
                "name": "Tom Ray",
                "rank": Rank.LIEUTENANT,
                "age": 34,
                "specialization": "Navigation",
                "years_experience": 4,
                "is_active": True,
            },
            {
                "member_id": "C102",
                "name": "Eva Stone",
                "rank": Rank.OFFICER,
                "age": 83,
                "specialization": "Engineering",
                "years_experience": 3,
                "is_active": True,
            },
            {
                "member_id": "C103",
                "name": "Mike Nova",
                "rank": Rank.CADET,
                "age": 22,
                "specialization": "Science",
                "years_experience": 5,
                "is_active": True,
            },
            {
                "member_id": "C104",
                "name": "Lina Frost",
                "rank": Rank.OFFICER,
                "age": 28,
                "specialization": "Medical",
                "years_experience": 6,
                "is_active": True,
            },
        ],
        "mission_status": "planned",
        "budget_millions": 1800.0,
    }
    mission: SpaceMission = SpaceMission(**valid_data)
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.value}) - "
              f"{member.specialization}")
    print("=========================================\n")
    try:
        mission = SpaceMission(**invalid_data)
    except ValueError as e:
        print(f"\033[31m{e}\033[0m")


if (__name__ == "__main__"):
    main()
