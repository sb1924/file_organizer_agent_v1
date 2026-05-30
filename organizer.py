import os
import shutil

FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov", ".mkv"],
    "Audio": [".mp3", ".wav"],
}


def get_category(file_name):
    ext = os.path.splitext(file_name)[1].lower()

    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category

    return "Others"


def organize_folder(path):
    if not os.path.exists(path):
        return "Folder does not exist"

    files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

    for file in files:
        category = get_category(file)

        folder_path = os.path.join(path, category)
        os.makedirs(folder_path, exist_ok=True)

        src = os.path.join(path, file)
        dest = os.path.join(folder_path, file)

        shutil.move(src, dest)

    return f"Organized {len(files)} files in {path}"