import os

def get_directory_size(directory):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(directory):
        for file in filenames:
            file_path = os.path.join(dirpath, file)
            if os.path.isfile(file_path):
                total_size += os.path.getsize(file_path)
    return total_size

# Path to your directory
directory_path = "Takeout"

size_in_bytes = get_directory_size(directory_path)
size_in_megabytes = size_in_bytes / (1024 * 1024)

print(f"Total size of '{directory_path}' is: {size_in_megabytes:.2f} MB")

