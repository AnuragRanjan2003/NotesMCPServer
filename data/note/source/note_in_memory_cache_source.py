import datetime

from data.note.model.note_data_model import NoteDataModel
from domain.notes.entity.note_data_base import NoteDataBase
from domain.notes.entity.note_data_source import NoteDataSource
from utils.concurrent_counter import ConcurrentCounter
from utils.concurrent_dict import ConcurrentDict


class NoteInMemoryCacheSource(NoteDataSource):

    def __init__(self, page_size: int = 4):
        self.__map_cache__ = ConcurrentDict()
        self.__page_size__ = page_size
        self.__counter__ = ConcurrentCounter(0)

    def get_note(self, note_id: int) -> NoteDataBase:
        return self.__map_cache__.get(note_id)

    def get_notes(self, page: int) -> list[NoteDataBase]:
        all_data = self.__map_cache__.values()
        start_ind = min(len(all_data) - 1, page * self.__page_size__)
        end_ind = min(start_ind + self.__page_size__, len(all_data))
        print(f"start {start_ind} end {end_ind}")
        return all_data[start_ind: end_ind]

    def add_note(self, title: str, body: str) -> NoteDataBase:
        note_id = self.__counter__.increment_and_get()
        data = NoteDataModel(note_id, title, body, datetime.datetime.now())
        self.__map_cache__.set(note_id, data)
        print(f"added note {data} at {note_id}")
        return data

    def delete_note(self, note_id: int) -> bool:
        if not self.__map_cache__.contains(note_id):
            return False
        self.__map_cache__.delete(note_id)
        return True

    @staticmethod
    def modify_note_by_dict(data: dict[str, object], old_note: NoteDataBase) -> NoteDataBase:
        for key in data:
            if key == "title":
                old_note.title = data[key]
            elif key == "body":
                old_note.body = data[key]
        return old_note

    def update_note(self, note_id: int, data: dict[str, object]) -> NoteDataBase:
        old_note = self.get_note(note_id)

        new_note = self.modify_note_by_dict(data, old_note)

        self.__map_cache__.set(note_id, new_note)
        return self.__map_cache__.get(note_id)


if __name__ == "__main__":
    source = NoteInMemoryCacheSource()
    print(source.add_note("hello", "dadasd").note_id)
    print(source.add_note("hello22", "22dadasd").note_id)
    print(source.get_notes(0))
    print(source.get_note(2))
    print(source.delete_note(2))
