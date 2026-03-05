import os
import shutil

def move_files_to_current_dir(current_dir, prefix='prefix_'):
    for root, dirs, files in os.walk(current_dir):
        if root == current_dir:
            continue

        for file in files:
            src_path = os.path.join(root, file)
            dest_path = os.path.join(current_dir, file)

            if os.path.exists(dest_path):
                new_dest_path = os.path.join(current_dir, prefix + file)
                shutil.move(src_path, new_dest_path)
                print(f"Moved and renamed: {src_path} to {new_dest_path}")
            else:
                shutil.move(src_path, dest_path)
                print(f"Moved: {src_path} to {dest_path}")

# Move all files from child directories to the current directory
move_files_to_current_dir(os.getcwd())

