from pydantic import BaseModel, Field, field_validator


class CreateRoomRequest(BaseModel):
    number: str = Field(
        min_length=1,
        max_length=20
    )
    capacity: int = Field(gt=0, le=1000)

class UpdateRoomRequest(BaseModel):
    number: str | None = Field(
        default=None,
        min_length=1,
        max_length=20
    )
    capacity: int | None = Field(default=None, gt=0, le=1000)