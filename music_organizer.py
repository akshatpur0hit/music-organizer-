#importing the libraries 
import os
import shutil

# Define the path to the main folder containing the music projects
folder_path = r"C:\Users\admin\Documents\Image-Line\FL Studio\Projects"

# Define subfolders in 3 categories i.e: demos, masters, and unfinished projects if they don't exist
folders = ["demos", "masters", "unfinished"]

# Create the subfolders and add a notes.txt file in each if it doesn't exist
for folder in folders:
    os.makedirs(os.path.join(folder_path, folder), exist_ok=True)
    notes_path = os.path.join(folder_path, folder, "notes.txt")
    if not os.path.exists(notes_path):
        with open(notes_path, "w") as notes_file:
            notes_file.write(f"Notes for {folder}:\n\n")
    
# Go through the main folder and move files to the appropriate subfolders based on their names
for root, dirs, files in os.walk(folder_path):
    for filename in files:
        file_path = os.path.join(root, filename)
        print(filename)
        if "_demo" in filename.lower():
            shutil.move(file_path, os.path.join(folder_path, "demos", filename))
        elif "_master" in filename.lower():
            shutil.move(file_path, os.path.join(folder_path, "masters", filename))
        elif "_unfinished" in filename.lower():
            shutil.move(file_path, os.path.join(folder_path, "unfinished", filename))


        print("Files have been organized into the respective folders.")