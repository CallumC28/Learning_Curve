import os
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
#import time

# Specify your directories here
DOWNLOADS_FOLDER = os.path.expanduser(r"C:\Users\cccin\Downloads") #File Path to the folder the images are originally downloaded to
PICTURES_FOLDER = os.path.expanduser(r"C:\Users\cccin\Pictures") #File Path to the folder the images will be moved to 

# Create the Pictures folder if it doesn't exist
# if not os.path.exists(PICTURES_FOLDER):
    #os.makedirs(PICTURES_FOLDER)

class ImageFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        file_extension = os.path.splitext(event.src_path)[1].lower()
        if file_extension in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']:
            self.move_to_pictures(event.src_path)

    def move_to_pictures(self, src_path):
        file_name = os.path.basename(src_path)
        dest_path = os.path.join(PICTURES_FOLDER, file_name)
        try:
            shutil.move(src_path, dest_path)
            print(f"Moved: {file_name} to {PICTURES_FOLDER}")
        except Exception as e:
            print(f"Failed to move {file_name}: {e}")

if __name__ == "__main__":
    event_handler = ImageFileHandler()
    observer = Observer()
    observer.schedule(event_handler, DOWNLOADS_FOLDER, recursive=False)
    observer.start()
    print(f"Monitoring {DOWNLOADS_FOLDER} for new image files...")

    try:
        #while True:
            #time.sleep(1)
        while True:
            pass
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
