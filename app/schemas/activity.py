from __future__ import annotations

from typing import Optional

from pydantic import BaseModel


class ActivitySimple(BaseModel):
    id: int
    name: str
    level: int
    parent_id: Optional[int] = None

    model_config = {"from_attributes": True}


class ActivityTree(BaseModel):
    id: int
    name: str
    level: int
    parent_id: Optional[int] = None
    children: list[ActivityTree] = []

    model_config = {"from_attributes": True}


ActivityTree.model_rebuild()
