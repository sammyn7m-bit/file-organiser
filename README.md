# Automated File Organiser

The first project in my Python learning pathway. This utility script automates the cleanup of messy storage folders by mapping file extensions into structured directories.

## Features
- **Pathlib Architecture**: Uses modern object-oriented system paths instead of legacy strings.
- **Production Logging**: Records execution history and errors to a persistent local log file.
- **Collision Prevention**: Automatically updates file names with timestamps if target matches exist.
- **Robust Exception Handling**: Prevents terminal crashes from file lockouts or permission issues.

#How to run
python file_organiser.py
