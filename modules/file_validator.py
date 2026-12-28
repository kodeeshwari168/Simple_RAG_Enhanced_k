from pathlib import Path

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}

MAX_FILE_SIZE_MB = 20


def validate_file(file_path):

    path = Path(file_path)

    # Check whether file exists
    if not path.exists():
        return False, "File does not exist"

    # Check whether it is a file
    if not path.is_file():
        return False, "Path is not a file"

    # Check file extension
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return False, "Unsupported file format"

    # Check file size
    file_size_mb = path.stat().st_size / (1024 * 1024)

    if file_size_mb > MAX_FILE_SIZE_MB:
        return False, "File size exceeds 20 MB"

    # Check empty file
    if file_size_mb == 0:
        return False, "File is empty"

    return True, f"Valid {path.suffix.upper()} file: {path.name}"