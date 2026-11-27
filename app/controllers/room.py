from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.dependency import get_db, get_current_user
from app.models.user import User
from app.requests.room import CreateRoomRequest, UpdateRoomRequest
from app.responses.room import RoomResponse, DetailRoomResponse
from app.services import room as room_service

router = APIRouter()


@router.get("/", response_model=list[RoomResponse])
def get_rooms(db: Session = Depends(get_db)):
    return room_service.get_rooms(db)


@router.get("/{id}", response_model=DetailRoomResponse)
def get_room(id: int, db: Session = Depends(get_db)):
    return room_service.get_room_by_id(db, id)


@router.post("/", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
def create_room(
    data: CreateRoomRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return room_service.create_room(db, data)


@router.patch("/{id}", response_model=RoomResponse, status_code=status.HTTP_200_OK)
def update_room(
    id: int,
    data: UpdateRoomRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return room_service.update_room(db, id, data)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_room(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    room_service.delete_room(db, id)
