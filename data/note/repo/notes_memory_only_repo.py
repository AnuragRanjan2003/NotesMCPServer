

from data.note.source.note_in_memory_cache_source import NoteInMemoryCacheSource
from domain.notes.entity.note_data_base import NoteDataBase
from domain.notes.repo.notes_repository_base import NotesRepositoryBase


class NotesMemoryOnlyRepo(NotesRepositoryBase):
    def __init__(self):
        self.data_source = NoteInMemoryCacheSource()
        super().__init__(self.data_source)

    def get_note_by_id(self, note_id: int) -> NoteDataBase:
        return super().get_note_by_id(note_id)

    def get_all_notes(self, page: int) -> list[NoteDataBase]:
        return super().get_all_notes(page)

    def add_new_note(self, title: str, body: str) -> NoteDataBase:
        return super().add_new_note(title, body)

    def delete_note_by_id(self, note_id: int) -> bool:
        return super().delete_note_by_id(note_id)

    def update_note_by_id(self, note_id: int, data: NoteDataBase) -> NoteDataBase:
        return super().update_note_by_id(note_id, data)
