import os
import sys

def rename_directories(root_dir):
    for root, dirs, files in os.walk(root_dir, topdown=False):
        for dir in dirs:
            dir_path = os.path.join(root, dir)
            new_dir = ''.join(['_' if not c.isalnum() else c for c in dir])
            new_dir_path = os.path.join(root, new_dir)
            if dir_path != new_dir_path:
                if os.path.exists(new_dir_path):
                    print(f"Error: Directory {new_dir_path} already exists.")
                    sys.exit(1)
                os.rename(dir_path, new_dir_path)
                print(f"Renamed directory: {dir_path} -> {new_dir_path}")

def rename_files(root_dir):
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            file_path = os.path.join(root, file)
            new_file = ''.join(['_' if not c.isalnum() else c for c in file])
            new_file_path = os.path.join(root, new_file)
            if file_path != new_file_path:
                if os.path.exists(new_file_path):
                    print(f"Error: File {new_file_path} already exists.")
                    sys.exit(1)
                os.rename(file_path, new_file_path)
                print(f"Renamed file: {file_path} -> {new_file_path}")

# Set the root directory
root_directory = os.getcwd()

# Rename directories
rename_directories(root_directory)

# Rename files
rename_files(root_directory)

