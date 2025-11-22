import datetime
from dataclasses import dataclass

from domain.notes.entity.note_data_base import NoteDataBase


@dataclass
class NoteDataModel(NoteDataBase):
    note_id: int
    title: str
    body: str
    created_on: datetime.datetime
