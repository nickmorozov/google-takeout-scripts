import os
import shutil

def merge_directories(src, dst):
    for root, dirs, files in os.walk(src):
        relative_path = os.path.relpath(root, src)
        dest_path = os.path.join(dst, relative_path)

        if not os.path.exists(dest_path):
            os.makedirs(dest_path)

        for file in files:
            src_file = os.path.join(root, file)
            dst_file = os.path.join(dest_path, file)

            if os.path.exists(dst_file):
                if os.path.getsize(src_file) != os.path.getsize(dst_file):
                    raise FileExistsError(f"File {dst_file} already exists and differs in size from {src_file}")

            shutil.move(src_file, dst_file)

# Paths to your directories
src_dirs = [f"t{i}/Takeout/Google Photos" for i in range(1, 13)]
dst_dir = "Takeout/Google Photos"

for src_dir in src_dirs:
    try:
        merge_directories(src_dir, dst_dir)
    except FileExistsError as e:
        print(e)
        break

