import os
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s')

list_of_files = [
    "src/__init__.py",
    "src/helper.py",
    "src/prompt.py",
    ".env",
    "setup.py",
    "app.py",
    "research/trials.ipynb"
]

for file in list_of_files:
    path_obj = Path(file)
    filedir = path_obj.parent
    filename = path_obj.name

    # Create directories if they don't exist
    if filedir != Path():
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file: {filename}")

    # Create empty file if it doesn't exist or is empty
    if not path_obj.exists() or path_obj.stat().st_size == 0:
        with open(path_obj, "w") as f:
            pass
        logging.info(f"Creating empty file: {path_obj}")
    else:
        logging.info(f"{filename} already exists")
