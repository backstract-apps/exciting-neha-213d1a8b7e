from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Attempts(Base):
    __tablename__ = "attempts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    anonymous_id = Column(String, nullable=True)
    puzzle_id = Column(Integer)
    is_win = Column(Integer, nullable=True)
    mistakes_count = Column(Integer, nullable=True)
    started_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    completed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    sets_solved_count = Column(Integer, nullable=True)
    time_seconds = Column(Integer, nullable=True)
    tiles_order_snapshot = Column(String, nullable=True)
    sets_solved_order = Column(String, nullable=True)
    is_replay = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Packs(Base):
    __tablename__ = "packs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    description = Column(String, nullable=True)
    emoji_icon = Column(String, nullable=True)
    difficulty_mix = Column(String, nullable=True)
    puzzle_count = Column(Integer, nullable=True)
    display_order = Column(Integer, nullable=True)
    is_active = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PuzzleSets(Base):
    __tablename__ = "puzzle_sets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    puzzle_id = Column(Integer)
    category_title = Column(String)
    difficulty_tier = Column(String)
    answer_explanation = Column(String, nullable=True)
    decoy_notes = Column(String, nullable=True)
    color_tier = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Puzzles(Base):
    __tablename__ = "puzzles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    pack_id = Column(Integer, nullable=True)
    title = Column(String)
    content = Column(String, nullable=True)
    status = Column(String, nullable=True)
    scheduled_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    mode = Column(String, nullable=True)
    difficulty_overall = Column(String, nullable=True)
    created_by = Column(String, nullable=True)
    published_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Tiles(Base):
    __tablename__ = "tiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    puzzle_id = Column(Integer)
    content = Column(String)
    display_type = Column(String)
    position_index = Column(Integer)
    puzzle_set_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    anonymous_id = Column(String, nullable=True)
    display_name = Column(String, nullable=True)
    last_active_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserStats(Base):
    __tablename__ = "user_stats"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    current_streak = Column(Integer, nullable=True)
    longest_streak = Column(Integer, nullable=True)
    last_solved_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    total_solves = Column(Integer, nullable=True)
    total_wins = Column(Integer, nullable=True)
    favorite_pack_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


