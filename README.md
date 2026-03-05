# google-takeout-scripts

Scripts used to process Google Takeout exports. All Python scripts use stdlib only (no dependencies).

## Scripts

| Script | Purpose |
|--------|---------|
| `google_takeout.zsh` | Download Google Takeout archives via Drive API |
| `compare_directories.py` | Compare file counts and sizes between source dirs and a destination |
| `find_orphaned_files.py` | Find files that exist in one location but not another |
| `merge_photos.py` | Merge photo directories (error on conflict) |
| `merge_overwrite_photos.py` | Merge photo directories (overwrite on conflict) |
| `move_files.py` | Flatten files from subdirectories into current dir |
| `sanitize_names.py` | Replace non-alphanumeric characters in filenames with underscores |
