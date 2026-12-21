from pydantic import BaseModel, ConfigDict, Field

class LabResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    img: str | None = None
    location: str
    capacity: int
    open_time: str
    close_time: str
    status: int

    model_config = ConfigDict(from_attributes=True)


class LabCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    description: str | None = None
    img: str | None = None
    location: str = Field(min_length=1)
    capacity: int = Field(default=0, ge=0)
    open_time: str
    close_time: str
    status: int = Field(default=1, ge=0, le=1)


class LabUpdateRequest(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = None
    img: str | None = None
    location: str | None = Field(default=None, min_length=1)
    capacity: int | None = Field(default=None, ge=0)
    open_time: str | None = None
    close_time: str | None = None
    status: int | None = Field(default=None, ge=0, le=1)

