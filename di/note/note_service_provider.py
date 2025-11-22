from data.note.repo.notes_memory_only_repo import NotesMemoryOnlyRepo
from domain.notes.entity.note_data_source import NoteDataSource
from domain.notes.repo.notes_repository_base import NotesRepositoryBase


class NoteServiceProvider:


    @staticmethod
    def get_notes_repository() -> NotesRepositoryBase:
        return NotesMemoryOnlyRepo()


    def get_notes_data_source(self) -> NoteDataSource:
        pass



