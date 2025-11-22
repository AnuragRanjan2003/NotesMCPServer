import datetime
from abc import ABC


class NoteDataBase(ABC):

    def __init__(self, note_id: int, title: str, body: str, created_on: datetime.datetime):
        self.note_id = note_id
        self.title = title
        self.body = body
        self.created_on = created_on
