from langchain.tools import tool
from organizer import organize_folder


@tool
def organize_files(folder_path: str) -> str:
    """
    Organize files in a folder into categories.
    Example input: '/Users/yourname/Downloads'
    """
    return organize_folder(folder_path)