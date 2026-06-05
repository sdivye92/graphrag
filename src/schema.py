from pydantic import BaseModel


class Entity(BaseModel):
    name: str
    entity_type: str
    description: str


class Relationship(BaseModel):
    source: str
    target: str
    relation: str
    description: str


class GraphExtraction(BaseModel):
    entities: list[Entity]
    relationships: list[Relationship]