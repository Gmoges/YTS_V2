
import json
import shutil
from pathlib import Path
from copy import deepcopy


# ==========================================
# YOTOR V2 - STORAGE SYSTEM
# ==========================================

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

PROGRESS_FILE = DATA_DIR / "progress.json"
LIBRARY_FILE = DATA_DIR / "learning_library.json"
TOPICS_FILE = DATA_DIR / "topic_list.json"

# Old V1 file
V1_FILE = BASE_DIR / "yotor_progress.json"


DEFAULT_PROGRESS = {
    "attendance": {},
    "protected_days": [],
    "freeze": {
        "available": False,
        "earned_total": 0,
        "used_total": 0,
        "earning_progress": 0
    }
}

DEFAULT_LIBRARY = {
    "topics": {}
}

DEFAULT_TOPICS = {
    "topics": [],
    "total_topics": 0
}


# ==========================================
# GENERAL JSON FUNCTIONS
# ==========================================

def save_json(file_path, data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_json(file_path, default_data):
    if not file_path.exists():
        data = deepcopy(default_data)
        save_json(file_path, data)
        return data

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()

            if not content:
                raise json.JSONDecodeError(
                    "File is empty", "", 0
                )

            return json.loads(content)

    except (json.JSONDecodeError, UnicodeDecodeError) as error:

        # Preserve the damaged file before repairing it.
        backup_path = file_path.with_name(
            file_path.name + ".corrupt"
        )

        counter = 1

        while backup_path.exists():
            backup_path = file_path.with_name(
                file_path.name + f".corrupt{counter}"
            )
            counter += 1

        shutil.copy2(file_path, backup_path)

        print(f"\nWARNING: {file_path.name} could not be read.")
        print(f"Original file preserved as: {backup_path.name}")
        print("Creating a fresh JSON file...\n")

        data = deepcopy(default_data)
        save_json(file_path, data)

        return data


# ==========================================
# V1 DATA MIGRATION
# ==========================================

def migrate_v1_data():
    if not V1_FILE.exists():
        return deepcopy(DEFAULT_PROGRESS)

    try:
        with open(V1_FILE, "r", encoding="utf-8") as file:
            old_data = json.load(file)

        if not isinstance(old_data, dict):
            return deepcopy(DEFAULT_PROGRESS)

        return {
            "attendance": old_data,
            "protected_days": [],
            "freeze": {
                "available": False,
                "earned_total": 0,
                "used_total": 0,
                "earning_progress": 0
            }
        }

    except (json.JSONDecodeError, UnicodeDecodeError):
        print("WARNING: Could not migrate old V1 data.")
        return deepcopy(DEFAULT_PROGRESS)


# ==========================================
# INITIALIZE STORAGE
# ==========================================

def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Progress
    if not PROGRESS_FILE.exists():
        progress_data = migrate_v1_data()
        save_json(PROGRESS_FILE, progress_data)
    else:
        progress_data = load_json(
            PROGRESS_FILE, DEFAULT_PROGRESS
        )

    if not isinstance(progress_data, dict):
        progress_data = deepcopy(DEFAULT_PROGRESS)

    progress_data.setdefault("attendance", {})
    progress_data.setdefault("protected_days", [])
    progress_data.setdefault("freeze", {})

    freeze = progress_data["freeze"]

    freeze.setdefault("available", False)
    freeze.setdefault("earned_total", 0)
    freeze.setdefault("used_total", 0)
    freeze.setdefault("earning_progress", 0)

    save_progress(progress_data)

    # Learning library
    library_data = load_json(
        LIBRARY_FILE, DEFAULT_LIBRARY
    )

    if not isinstance(library_data, dict):
        library_data = deepcopy(DEFAULT_LIBRARY)

    library_data.setdefault("topics", {})
    save_library(library_data)

    # Topic directory
    topics_data = load_json(
        TOPICS_FILE, DEFAULT_TOPICS
    )

    if not isinstance(topics_data, dict):
        topics_data = deepcopy(DEFAULT_TOPICS)

    topics_data.setdefault("topics", [])
    topics_data.setdefault("total_topics", 0)

    save_topics(topics_data)

    print("YOTOR V2 storage initialized successfully!")


# ==========================================
# PROGRESS STORAGE
# ==========================================

def load_progress():
    return load_json(PROGRESS_FILE, DEFAULT_PROGRESS)


def save_progress(data):
    save_json(PROGRESS_FILE, data)


# ==========================================
# LEARNING LIBRARY STORAGE
# ==========================================

def load_library():
    return load_json(LIBRARY_FILE, DEFAULT_LIBRARY)


def save_library(data):
    save_json(LIBRARY_FILE, data)


# ==========================================
# TOPIC DIRECTORY STORAGE
# ==========================================

def load_topics():
    return load_json(TOPICS_FILE, DEFAULT_TOPICS)


def save_topics(data):
    save_json(TOPICS_FILE, data)
