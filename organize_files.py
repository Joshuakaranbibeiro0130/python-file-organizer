import os
import shutil

# Folder to organize
source_folder = "downloads"

# Create folders if they don't exist
folders = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
}

for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    if os.path.isfile(file_path):
        for folder, extensions in folders.items():
            if any(file.endswith(ext) for ext in extensions):
                folder_path = os.path.join(source_folder, folder)

                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)

                shutil.move(file_path, os.path.join(folder_path, file))
                break

print("Files organized successfully!")
