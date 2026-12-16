#!/usr/bin/python3
"""Review-specific SQLAlchemy repositor"""
from app.models.review import Review
from app.persistence.repository import SQLAlchemyRepository


class ReviewRepository(SQLAlchemyRepository):
    """Repository for Review-specific database"""

    def __init__(self):
        super().__init__(Review)
