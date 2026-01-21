from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    last_login_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    last_login_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    location_lat: Optional[float]=None
    location_lon: Optional[float]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    location_lat: Optional[float]=None
    location_lon: Optional[float]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    user1_id: Optional[Union[int, float]]=None
    user2_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    matched_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    user1_id: Optional[Union[int, float]]=None
    user2_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    matched_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    sent_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    sent_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reports(BaseModel):
    reporter_id: Optional[Union[int, float]]=None
    reported_id: Optional[Union[int, float]]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReports(BaseModel):
    reporter_id: Optional[Union[int, float]]=None
    reported_id: Optional[Union[int, float]]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReports(BaseModel):
    reporter_id: Optional[Any]=None
    reported_id: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportsId(BaseModel):
    id: Any = Field(...)
    reporter_id: Optional[Any]=None
    reported_id: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    age: Optional[Any]=None
    location_lat: Optional[Any]=None
    location_lon: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    age: Optional[Any]=None
    location_lat: Optional[Any]=None
    location_lon: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[Any]=None
    last_login_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: Any = Field(...)
    user1_id: Optional[Any]=None
    user2_id: Optional[Any]=None
    status: Optional[str]=None
    matched_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Any = Field(...)
    match_id: Optional[Any]=None
    sender_id: Optional[Any]=None
    content: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[Any]=None
    sender_id: Optional[Any]=None
    content: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    user1_id: Optional[Any]=None
    user2_id: Optional[Any]=None
    status: Optional[str]=None
    matched_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[Any]=None
    last_login_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
