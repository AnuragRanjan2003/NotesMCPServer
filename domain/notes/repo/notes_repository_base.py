from abc import ABC

from domain.notes.entity.note_data_base import NoteDataBase
from domain.notes.entity.note_data_source import NoteDataSource


class NotesRepositoryBase(ABC):

    def __init__(self, data_source: NoteDataSource):
        self.data_source = data_source

    def get_note_by_id(self, note_id: int) -> NoteDataBase:
        return self.data_source.get_note(note_id)

    def get_all_notes(self, page: int) -> list[NoteDataBase]:
        return self.data_source.get_notes(page)

    def add_new_note(self, title: str, body: str) -> NoteDataBase:
        return self.data_source.add_note(title, body)

    def delete_note_by_id(self, note_id: int) -> bool:
        return self.data_source.delete_note(note_id)

    def update_note_by_id(self, note_id: int, data: dict[str, object]) -> NoteDataBase:
        return self.data_source.update_note(note_id, data)
