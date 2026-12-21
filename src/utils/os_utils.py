import os


def get_data_directory_or_fail():
    data_dir = os.environ.get("DATA_DIR")
    if data_dir is None:
        raise ValueError("DATA_DIR environment variable is not set")
    return data_dir
