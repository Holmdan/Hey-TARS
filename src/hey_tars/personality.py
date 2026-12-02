from pydantic import BaseModel, Field


class PersonalityConfig(BaseModel):
    humor: int = Field(default=75, ge=0, le=100)
    initiative: int = Field(default=40, ge=0, le=100)
    talkativeness: int = Field(default=30, ge=0, le=100)
