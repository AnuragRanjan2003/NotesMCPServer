from domain.notes.entity.note_data_base import NoteDataBase
from domain.notes.entity.note_data_source import NoteDataSource


class NotesDBSource(NoteDataSource):

    def get_note(self, note_id: int) -> NoteDataBase | None:
        pass

    def get_notes(self, page: int) -> list[NoteDataBase]:
        pass

    def add_note(self, title: str, body: str) -> NoteDataBase:
        pass

    def delete_note(self, note_id: int) -> bool:
        pass

    def update_note(self, note_id: int, data: NoteDataBase) -> NoteDataBase:
        pass