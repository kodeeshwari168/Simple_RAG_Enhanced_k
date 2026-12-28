import time
from pathlib import Path

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class DocumentHandler(FileSystemEventHandler):

    def on_created(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        if file_path.suffix.lower() in [".txt", ".pdf", ".docx"]:
            print(f"New document detected: {file_path.name}")

    def on_modified(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        if file_path.suffix.lower() in [".txt", ".pdf", ".docx"]:
            print(f"Document modified: {file_path.name}")


def start_file_watcher(folder_path):
    folder = Path(folder_path)
    folder.mkdir(parents=True, exist_ok=True)

    event_handler = DocumentHandler()
    observer = Observer()

    observer.schedule(
        event_handler,
        str(folder),
        recursive=False
    )

    observer.start()
    print(f"File watcher started: {folder}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("File watcher stopped.")

    observer.join()