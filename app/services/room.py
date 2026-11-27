from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models import Room
from app.repositories import room as room_repository
from app.requests.room import CreateRoomRequest, UpdateRoomRequest


def get_rooms(db: Session) -> list[Room]:
    return room_repository.get_rooms(db)

def get_room_by_id(db: Session, room_id: int) -> Room:
    room = room_repository.get_room_by_id(db, room_id)

    if room is None:
        raise HTTPException(status_code=404, detail="Room not found")

    return room

def _ensure_number_is_free(db: Session, number: str, exclude_room_id: int | None = None) -> None:
    existing = room_repository.get_room_by_number(db, number)
    if existing is not None and existing.id != exclude_room_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Room with this number already exists",
        )

def create_room(db: Session, data: CreateRoomRequest) -> Room:
    _ensure_number_is_free(db, data.number)
    room = room_repository.create_room(db, data.number, data.capacity)
    db.commit()
    return room

def update_room(db: Session, room_id: int, data: UpdateRoomRequest) -> Room:
    room = get_room_by_id(db, room_id)
    if data.number is not None:
        _ensure_number_is_free(db, data.number, exclude_room_id=room.id)

    room = room_repository.update_room(db, room, data.number, data.capacity)
    db.commit()
    return room

def delete_room(db: Session, room_id: int) -> None:
    room = get_room_by_id(db, room_id)
    room_repository.delete_room_with_bookings(db, room)
    db.commit()
