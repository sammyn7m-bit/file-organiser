import logging
import os
import shutil
from datetime import datetime
from pathlib import Path

#Setup Logging Configuration
logging.basicConfig(
    filename="organiser_history.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

# Define Category Mappings (File Extension -> Folder Name)
EXTENSION_MAP = {
    # Documents
    ".pdf": "Documents",
    ".docx": "Documents",
    ".doc": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    # Audio/Video
    ".mp4": "Media",
    ".mkv": "Media",
    ".mp3": "Media",
    # Archives
    ".zip": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    # Installers
    ".exe": "Installers",
    ".dmg": "Installers",
    ".apk": "Installers",
}


def organise_directory(target_dir_path):
    """Scans a directory and sorts files into categorized subfolders."""
    target_path = Path(target_dir_path)

    # Verify directory exists
    if not target_path.exists() or not target_path.is_dir():
        print(f"Error: The directory '{target_dir_path}' does not exist.")
        return

    print(f"Starting organization in: {target_path.resolve()}\n")
    logging.info(f"Started folder organization for directory: {target_path.resolve()}")

    moved_count = 0

    # Iterate over all items in the target directory
    for item in target_path.iterdir():
        # Skip directories and skip the python script/log files themselves
        if item.is_dir() or item.name in [
            "file_organiser.py",
            "organiser_history.log",
        ]:
            continue

        # Get file extension in lowercase
        file_ext = item.suffix.lower()

        # Determine target folder name based on extension, default to 'Others'
        folder_name = EXTENSION_MAP.get(file_ext, "Others")
        destination_folder = target_path / folder_name

        try:
            # Create subfolder securely if it doesn't exist
            destination_folder.mkdir(exist_ok=True)

            # Define the exact file destination path
            destination_file = destination_folder / item.name

            if destination_file.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_name = f"{item.stem}_{timestamp}{item.suffix}"
                destination_file = destination_folder / new_name

            #move the file
            shutil.move(str(item), str(destination_file))

            log_msg = f"Moved: '{item.name}' -> '{folder_name}/{destination_file.name}'"
            print(f"Success. {log_msg}")
            logging.info(log_msg)
            moved_count += 1

        except PermissionError:
            err_msg = (
                f"Permission Denied: Could not move '{item.name}'. File may be open."
            )
            print(f"{err_msg}")
            logging.error(err_msg)
        except Exception as e:
            err_msg = f"Failed to move '{item.name}'. Error: {str(e)}"
            print(f"{err_msg}")
            logging.critical(err_msg)

    print(f"\nOrganization complete. Total files moved: {moved_count}")
    logging.info(f"Organization finished. Total files moved: {moved_count}\n")


if __name__ == "__main__":
    # Ask the user for the directory path they want to clean up
    user_input = input(
        "Enter the absolute path of the folder to organise (or press Enter for current folder): "
    ).strip()

    # Default to current working directory if input is empty
    target_directory = user_input if user_input else os.getcwd()
    organise_directory(target_directory)
    
