import os
import shutil

file_type_mappings = {
    "jpg": "Images",
    "jpeg": "Images",
    "png": "Images",
    "gif": "Images",
    "bmp": "Images",
    "mp4": "Videos",
    "mov": "Videos",
    "avi": "Videos",
    "mkv": "Videos",
    "mp3": "Audio",
    "wav": "Audio",
    "flac": "Audio",
    "pdf": "Documents",
    "doc": "Documents",
    "docx": "Documents",
    "txt": "Documents",
    "xlsx": "Documents",
    "ppt": "Documents",
    "zip": "Archives",
    "rar": "Archives",
    "7z": "Archives",
    "tar": "Archives",
    "gz": "Archives",
    "bz2": "Archives",
    "exe": "Applications",
    "msi": "Applications",
    "apk": "Applications",
}

while True:
    target_directory = input("Enter the path of the directory to organize: ")

    if not os.path.isdir(target_directory):
        print("The provided path is not a valid directory.")
        continue

    with os.scandir(target_directory) as entries:
        found_files = (entry for entry in entries if entry.is_file())
        for found_file in found_files:

            file_extension = found_file.name.split(".")[-1].lower()

            found_mapping = file_type_mappings.get(file_extension, "Others")

            os.path.exists(os.path.join(target_directory, found_mapping)) or os.mkdir(
                os.path.join(target_directory, found_mapping))

            shutil.move(found_file.path, os.path.join(
                target_directory, found_mapping, found_file.name))
        break
