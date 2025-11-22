from mcp.server.fastmcp import FastMCP

from di.note.note_service_provider import NoteServiceProvider

server_name = "NotesMCP"

mcp = FastMCP(server_name, json_response=True)

notesRepo = NoteServiceProvider.get_notes_repository()


@mcp.tool()
def get_note(note_id: int) -> str:
    """
    get a single note by its id
    :param note_id: the id of the note to fetch
    :return: content s of the note if it exists
    """
    return str(notesRepo.get_note_by_id(note_id)) or "No note"


@mcp.tool()
def add_note(title: str, body: str) -> str:
    """
    add a note
    :param title: the title of the note
    :param body: the body of the note
    :return: content of the saved note.
    """
    return str(notesRepo.add_new_note(title, body))


@mcp.tool()
def get_notes_paginated(page: int) -> list[str]:
    """
       get multiple notes in batches of 4 called a page.
       :param page: starting form 0 , the page number of notes to fetch
       :return: content of all the notes in a batch as list
       """
    return [str(note) for note in notesRepo.get_all_notes(page)]


@mcp.tool()
def delete_note_by_id(note_id: int)->str:
    """
    delete a single note
    :param note_id: id of note to delete
    :return: a message regarding the deletion process
    """
    try:
        deleted = notesRepo.delete_note_by_id(note_id)
        if deleted:
            return "Note successfully deleted"
        else:
            return "Note could not be deleted"
    except Exception as e:
        return str(e)


@mcp.tool()
def update_note_by_id(note_id: int, title: str = None, body: str = None):
    """
    update a note's content by its id
    :param note_id: id of the note
    :param title: [optional] new title
    :param body: [optional] new body
    :return: content of updated note as string
    """
    try:
        update_data = {}
        if title is not None:
            update_data["title"] = title
        if body is not None:
            update_data["body"] = body

        return str(notesRepo.update_note_by_id(note_id, update_data))

    except Exception as e:
        return str(e)
