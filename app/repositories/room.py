from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.room import Room

def get_rooms(db: Session) -> list[Room]:
    return db.query(Room).all()

def get_room_by_id(db: Session, room_id: int) -> Room | None:
    return db.get(Room, room_id)

def get_room_by_number(db: Session, number: str) -> Room | None:
    return db.query(Room).filter(Room.number == number).first()

def create_room(db: Session, number: str, capacity: int) -> Room:
    room = Room(number=number, capacity=capacity)
    db.add(room)
    db.flush()
    db.refresh(room)

    return room

def update_room(db: Session, room: Room, number: str | None, capacity: int | None) -> Room:
    if number is not None:
        room.number = number
    if capacity is not None:
        room.capacity = capacity

    db.flush()
    db.refresh(room)
    return room

def delete_room_with_bookings(db: Session, room: Room) -> None:
    db.query(Booking).filter(Booking.room_id == room.id).delete(synchronize_session=False)
    db.expire(room, ["bookings"])
    db.delete(room)
    db.flush()
