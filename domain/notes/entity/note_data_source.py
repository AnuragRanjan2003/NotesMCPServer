from abc import ABC, abstractmethod

from domain.notes.entity.note_data_base import NoteDataBase


class NoteDataSource(ABC):

    @abstractmethod
    def get_note(self, note_id: int) -> NoteDataBase | None:
        pass

    @abstractmethod
    def get_notes(self, page: int) -> list[NoteDataBase]:
        pass

    @abstractmethod
    def add_note(self, title: str, body: str) -> NoteDataBase:
        pass

    @abstractmethod
    def delete_note(self, note_id: int) -> bool:
        pass

    @abstractmethod
    def update_note(self, note_id: int, data: dict[str, object]) -> NoteDataBase:
        pass
