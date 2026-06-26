from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Attempts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    puzzle_id: int
    is_win: Optional[Union[int, float]]=None
    mistakes_count: Optional[Union[int, float]]=None
    started_at_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    sets_solved_count: Optional[Union[int, float]]=None
    time_seconds: Optional[Union[int, float]]=None
    tiles_order_snapshot: Optional[str]=None
    sets_solved_order: Optional[str]=None
    is_replay: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadAttempts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    puzzle_id: int
    is_win: Optional[Union[int, float]]=None
    mistakes_count: Optional[Union[int, float]]=None
    started_at_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    sets_solved_count: Optional[Union[int, float]]=None
    time_seconds: Optional[Union[int, float]]=None
    tiles_order_snapshot: Optional[str]=None
    sets_solved_order: Optional[str]=None
    is_replay: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Packs(BaseModel):
    name: str
    description: Optional[str]=None
    emoji_icon: Optional[str]=None
    difficulty_mix: Optional[str]=None
    puzzle_count: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPacks(BaseModel):
    name: str
    description: Optional[str]=None
    emoji_icon: Optional[str]=None
    difficulty_mix: Optional[str]=None
    puzzle_count: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PuzzleSets(BaseModel):
    puzzle_id: int
    category_title: str
    difficulty_tier: str
    answer_explanation: Optional[str]=None
    decoy_notes: Optional[str]=None
    color_tier: int
    created_at_dt: Optional[Any]=None


class ReadPuzzleSets(BaseModel):
    puzzle_id: int
    category_title: str
    difficulty_tier: str
    answer_explanation: Optional[str]=None
    decoy_notes: Optional[str]=None
    color_tier: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Puzzles(BaseModel):
    pack_id: Optional[Union[int, float]]=None
    title: str
    content: Optional[str]=None
    status: Optional[str]=None
    scheduled_date_dt: Optional[Any]=None
    mode: Optional[str]=None
    difficulty_overall: Optional[str]=None
    created_by: Optional[str]=None
    published_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadPuzzles(BaseModel):
    pack_id: Optional[Union[int, float]]=None
    title: str
    content: Optional[str]=None
    status: Optional[str]=None
    scheduled_date_dt: Optional[Any]=None
    mode: Optional[str]=None
    difficulty_overall: Optional[str]=None
    created_by: Optional[str]=None
    published_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tiles(BaseModel):
    puzzle_id: int
    content: str
    display_type: str
    position_index: int
    puzzle_set_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTiles(BaseModel):
    puzzle_id: int
    content: str
    display_type: str
    position_index: int
    puzzle_set_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    display_name: Optional[str]=None
    last_active_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    display_name: Optional[str]=None
    last_active_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserStats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    last_solved_date_dt: Optional[Any]=None
    total_solves: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    favorite_pack_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserStats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    last_solved_date_dt: Optional[Any]=None
    total_solves: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    favorite_pack_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserStats(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    last_solved_date_dt: Optional[str]=None
    total_solves: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    favorite_pack_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserStatsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    last_solved_date_dt: Optional[str]=None
    total_solves: Optional[Union[int, float]]=None
    total_wins: Optional[Union[int, float]]=None
    favorite_pack_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPacks(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    emoji_icon: Optional[str]=None
    difficulty_mix: Optional[str]=None
    puzzle_count: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPacksId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    emoji_icon: Optional[str]=None
    difficulty_mix: Optional[str]=None
    puzzle_count: Optional[Union[int, float]]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPuzzles(BaseModel):
    pack_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=200)
    content: Optional[str]=None
    status: Optional[str]=None
    scheduled_date_dt: Optional[str]=None
    mode: Optional[str]=None
    difficulty_overall: Optional[str]=None
    created_by: Optional[str]=None
    published_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPuzzlesId(BaseModel):
    id: str = Field(..., max_length=100)
    pack_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=200)
    content: Optional[str]=None
    status: Optional[str]=None
    scheduled_date_dt: Optional[str]=None
    mode: Optional[str]=None
    difficulty_overall: Optional[str]=None
    created_by: Optional[str]=None
    published_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttempts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    puzzle_id: Union[int, float] = Field(...)
    is_win: Optional[Union[int, float]]=None
    mistakes_count: Optional[Union[int, float]]=None
    started_at_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    sets_solved_count: Optional[Union[int, float]]=None
    time_seconds: Optional[Union[int, float]]=None
    tiles_order_snapshot: Optional[str]=None
    sets_solved_order: Optional[str]=None
    is_replay: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttemptsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    puzzle_id: Union[int, float] = Field(...)
    is_win: Optional[Union[int, float]]=None
    mistakes_count: Optional[Union[int, float]]=None
    started_at_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    sets_solved_count: Optional[Union[int, float]]=None
    time_seconds: Optional[Union[int, float]]=None
    tiles_order_snapshot: Optional[str]=None
    sets_solved_order: Optional[str]=None
    is_replay: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPuzzleSets(BaseModel):
    puzzle_id: Union[int, float] = Field(...)
    category_title: str = Field(..., max_length=100)
    difficulty_tier: str = Field(..., max_length=20)
    answer_explanation: Optional[str]=None
    decoy_notes: Optional[str]=None
    color_tier: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPuzzleSetsId(BaseModel):
    id: str = Field(..., max_length=100)
    puzzle_id: Union[int, float] = Field(...)
    category_title: str = Field(..., max_length=100)
    difficulty_tier: str = Field(..., max_length=20)
    answer_explanation: Optional[str]=None
    decoy_notes: Optional[str]=None
    color_tier: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    display_name: Optional[str]=None
    last_active_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    anonymous_id: Optional[str]=None
    display_name: Optional[str]=None
    last_active_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTiles(BaseModel):
    puzzle_id: Union[int, float] = Field(...)
    content: str = Field(..., max_length=100)
    display_type: str = Field(..., max_length=20)
    position_index: Union[int, float] = Field(...)
    puzzle_set_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTilesId(BaseModel):
    id: str = Field(..., max_length=100)
    puzzle_id: Union[int, float] = Field(...)
    content: str = Field(..., max_length=100)
    display_type: str = Field(..., max_length=20)
    position_index: Union[int, float] = Field(...)
    puzzle_set_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserStatsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserStatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPacksIdQueryParams(BaseModel):
    """Query parameter validation for get_packs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPuzzlesIdQueryParams(BaseModel):
    """Query parameter validation for get_puzzles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for get_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPuzzleSetsIdQueryParams(BaseModel):
    """Query parameter validation for get_puzzle_sets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePacksIdQueryParams(BaseModel):
    """Query parameter validation for delete_packs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePuzzlesIdQueryParams(BaseModel):
    """Query parameter validation for delete_puzzles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTilesIdQueryParams(BaseModel):
    """Query parameter validation for get_tiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePuzzleSetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_puzzle_sets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_tiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
