# Music Organizer

A Python tool that automatically organizes music production files into folders based on filename tags.

## How it works
- Add `_demo`, `_master`, or `_unfinished` to any filename
- Run the script and it automatically sorts your files into the right folders
- A `notes.txt` is created in each folder to jot down ideas for your tracks

## Why I built this
I'm a music producer and my project files were a mess. Built this to solve my own problem.

## Tech used
- Python
- os module
- shutil module

## How to use
1. Set the `folder_path` variable to your music folder
2. Rename your files with `_demo`, `_master`, or `_unfinished` tags
3. Run the script