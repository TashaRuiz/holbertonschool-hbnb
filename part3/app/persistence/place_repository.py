#!/usr/bin/python3
"""Place-specific SQLAlchemy repository"""
from app.models.place import Place
from app.persistence.repository import SQLAlchemyRepository


class PlaceRepository(SQLAlchemyRepository):
    """Repository for Place-specific database"""

    def __init__(self):
        super().__init__(Place)
