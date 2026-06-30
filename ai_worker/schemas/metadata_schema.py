from pydantic import BaseModel, Field

class MetadataSchema(BaseModel):
    genre: str = Field(description="Primary genre of the manuscript")
    themes: list[str] = Field(description="Major themes present in the story")
    characters: list[str] = Field(description="Important characters")
    summary: str = Field(description="Brief summary of the manuscript")