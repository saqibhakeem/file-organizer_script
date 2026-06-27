import os
import shutil

def organize_file(directory):

    file_types = {
        'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
        'Images': ['.jpg', '.jpeg', '.png', '.gif'],
        'Videos': ['.mp4', '.avi', '.mkv'],
        'Music': ['.mp3', '.wav', '.aac'],
        'Archives': ['.zip', '.rar', '.tar.gz'],
        'Applications': ['.exe', '.dmg', '.deb'],
        'Others': []
    }

    for subdir in file_types:
        os.makedirs(os.path.join(directory,subdir),exist_ok=True)

    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)

        if os.path.isfile(file_path):
            file_ext = os.path.splitext(file)[1].lower()
            moved = False

            for category, extension in file_types.items():
                if file_ext in extension:
                    shutil.move(file_path,os.path.join(directory,category,file))
                    moved = True
                    break
            if not moved:
                shutil.move(file_path,os.path.join(directory,'Others',file))
    
    print("Files organized successfully.")