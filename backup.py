import os
import sys
import shutil
from datetime import datetime

source = sys.argv[1]
destination = sys.argv[2]

if not os.path.isdir(source):
    print("Source directory does not exist")
    sys.exit()

if not os.path.isdir(destination):
    print("Destination directory does not exist")
    sys.exit()

for filename in os.listdir(source):
    src_path = os.path.join(source, filename)

    if os.path.isdir(src_path):
        continue

    dest_path = os.path.join(destination, filename)

    if os.path.exists(dest_path):
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        name, ext = os.path.splitext(filename)
        new_filename = f"{name}_{timestamp}{ext}"
        dest_path = os.path.join(destination, new_filename)

    # Copy the file
    shutil.copy(src_path, dest_path)
    print(f"Copied: {filename}")

print("Backup completed.")
