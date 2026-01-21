from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            pass

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        raise HTTPException(
            status_code=422,
            detail=f"Improper format in datetime: {date_string}. Expected YYYY-MM-DD or DD-MM-YYYY",
        )


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_reports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))

    reports_one = query.first()

    reports_one = (
        (
            reports_one.to_dict()
            if hasattr(reports_one, "to_dict")
            else vars(reports_one)
        )
        if reports_one
        else reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_one": reports_one},
    }
    return res


async def post_reports(
    request: Request,
    db: Session,
    raw_data: schemas.PostReports,
):
    reporter_id: Union[int, float] = raw_data.reporter_id
    reported_id: Union[int, float] = raw_data.reported_id
    reason: str = raw_data.reason
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "reason": reason,
        "status": status,
        "reported_id": reported_id,
        "reporter_id": reporter_id,
        "created_at_dt": created_at_dt,
    }
    new_reports = models.Reports(**record_to_be_added)
    db.add(new_reports)
    db.commit()
    # db.refresh(new_reports)
    reports_inserted_record = new_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_inserted_record": reports_inserted_record},
    }
    return res


async def put_reports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReportsId,
):
    id: Union[int, float] = raw_data.id
    reporter_id: Union[int, float] = raw_data.reporter_id
    reported_id: Union[int, float] = raw_data.reported_id
    reason: str = raw_data.reason
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))
    reports_edited_record = query.first()

    if reports_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "status": status,
            "reported_id": reported_id,
            "reporter_id": reporter_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(reports_edited_record, key, value)

        db.commit()

        # db.refresh(reports_edited_record)

        reports_edited_record = (
            reports_edited_record.to_dict()
            if hasattr(reports_edited_record, "to_dict")
            else vars(reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_edited_record": reports_edited_record},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    age: Union[int, float] = raw_data.age
    location_lat: float = raw_data.location_lat
    location_lon: float = raw_data.location_lon

    record_to_be_added = {
        "age": age,
        "name": name,
        "user_id": user_id,
        "location_lat": location_lat,
        "location_lon": location_lon,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    age: Union[int, float] = raw_data.age
    location_lat: float = raw_data.location_lat
    location_lon: float = raw_data.location_lon

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "user_id": user_id,
            "location_lat": location_lat,
            "location_lon": location_lon,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def get_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    matches_one = query.first()

    matches_one = (
        (
            matches_one.to_dict()
            if hasattr(matches_one, "to_dict")
            else vars(matches_one)
        )
        if matches_one
        else matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_one": matches_one},
    }
    return res


async def get_messages(request: Request, db: Session):

    query = db.query(models.Messages)

    messages_all = query.all()
    messages_all = (
        [new_data.to_dict() for new_data in messages_all]
        if messages_all
        else messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_all": messages_all},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_active: Union[int, float] = raw_data.is_active
    last_login_dt: str = convert_to_datetime(raw_data.last_login_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_active": is_active,
        "created_at_dt": created_at_dt,
        "last_login_dt": last_login_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_matches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMatchesId,
):
    id: Union[int, float] = raw_data.id
    user1_id: Union[int, float] = raw_data.user1_id
    user2_id: Union[int, float] = raw_data.user2_id
    status: str = raw_data.status
    matched_at_dt: str = convert_to_datetime(raw_data.matched_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))
    matches_edited_record = query.first()

    if matches_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user1_id": user1_id,
            "user2_id": user2_id,
            "created_at_dt": created_at_dt,
            "matched_at_dt": matched_at_dt,
        }.items():
            setattr(matches_edited_record, key, value)

        db.commit()

        # db.refresh(matches_edited_record)

        matches_edited_record = (
            matches_edited_record.to_dict()
            if hasattr(matches_edited_record, "to_dict")
            else vars(matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_edited_record": matches_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_matches(request: Request, db: Session):

    query = db.query(models.Matches)

    matches_all = query.all()
    matches_all = (
        [new_data.to_dict() for new_data in matches_all] if matches_all else matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_all": matches_all},
    }
    return res


async def put_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMessagesId,
):
    id: Union[int, float] = raw_data.id
    match_id: Union[int, float] = raw_data.match_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    sent_at_dt: str = convert_to_datetime(raw_data.sent_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "match_id": match_id,
            "sender_id": sender_id,
            "sent_at_dt": sent_at_dt,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()

        # db.refresh(messages_edited_record)

        messages_edited_record = (
            messages_edited_record.to_dict()
            if hasattr(messages_edited_record, "to_dict")
            else vars(messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_edited_record": messages_edited_record},
    }
    return res


async def delete_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        messages_deleted = record_to_delete.to_dict()
    else:
        messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_deleted": messages_deleted},
    }
    return res


async def get_reports(request: Request, db: Session):

    query = db.query(models.Reports)

    reports_all = query.all()
    reports_all = (
        [new_data.to_dict() for new_data in reports_all] if reports_all else reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_all": reports_all},
    }
    return res


async def post_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostMessages,
):
    match_id: Union[int, float] = raw_data.match_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    sent_at_dt: str = convert_to_datetime(raw_data.sent_at_dt)

    record_to_be_added = {
        "content": content,
        "match_id": match_id,
        "sender_id": sender_id,
        "sent_at_dt": sent_at_dt,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    # db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    messages_one = query.first()

    messages_one = (
        (
            messages_one.to_dict()
            if hasattr(messages_one, "to_dict")
            else vars(messages_one)
        )
        if messages_one
        else messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_one": messages_one},
    }
    return res


async def delete_reports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reports_deleted = record_to_delete.to_dict()
    else:
        reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_deleted": reports_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_matches(
    request: Request,
    db: Session,
    raw_data: schemas.PostMatches,
):
    user1_id: Union[int, float] = raw_data.user1_id
    user2_id: Union[int, float] = raw_data.user2_id
    status: str = raw_data.status
    matched_at_dt: str = convert_to_datetime(raw_data.matched_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user1_id": user1_id,
        "user2_id": user2_id,
        "created_at_dt": created_at_dt,
        "matched_at_dt": matched_at_dt,
    }
    new_matches = models.Matches(**record_to_be_added)
    db.add(new_matches)
    db.commit()
    # db.refresh(new_matches)
    matches_inserted_record = new_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_inserted_record": matches_inserted_record},
    }
    return res


async def delete_matches_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Matches)
    query = query.filter(and_(models.Matches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        matches_deleted = record_to_delete.to_dict()
    else:
        matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"matches_deleted": matches_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_active: Union[int, float] = raw_data.is_active
    last_login_dt: str = convert_to_datetime(raw_data.last_login_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_active": is_active,
            "created_at_dt": created_at_dt,
            "last_login_dt": last_login_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
