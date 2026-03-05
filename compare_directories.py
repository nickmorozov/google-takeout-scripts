import os

def get_directory_details(directory):
    total_size = 0
    file_count = 0
    filenames = []
    
    for dirpath, dirnames, filenames_list in os.walk(directory):
        for file in filenames_list:
            file_path = os.path.join(dirpath, file)
            if os.path.isfile(file_path):
                total_size += os.path.getsize(file_path)
                file_count += 1
                filenames.append(file_path)
    
    return total_size, file_count, filenames

# List of source directories
source_directories = ["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8", "t9", "t10", "t11", "t12"]
destination_directory = "Takeout"

# Get details for Takeout directory
takeout_size, takeout_file_count, takeout_filenames = get_directory_details(destination_directory)

# Initialize sum variables for source directories
total_source_size = 0
total_source_file_count = 0

# Get details for each source directory and sum them
for directory in source_directories:
    size_in_bytes, file_count, filenames = get_directory_details(directory)
    total_source_size += size_in_bytes
    total_source_file_count += file_count

# Convert sizes to megabytes
takeout_size_mb = takeout_size / (1024 * 1024)
total_source_size_mb = total_source_size / (1024 * 1024)

# Print comparison
print(f"Destination Directory: {destination_directory}")
print(f"  Total size: {takeout_size_mb:.2f} MB")
print(f"  File count: {takeout_file_count}")
print()

print(f"Sum of Source Directories: {', '.join(source_directories)}")
print(f"  Total size: {total_source_size_mb:.2f} MB")
print(f"  File count: {total_source_file_count}")
print()

# Optionally print exact filenames for debugging purposes
# Uncomment the following lines to print filenames
# print("Destination Filenames:")
# print(takeout_filenames)
# print()
# print("Source Filenames:")
# for directory in source_directories:
#     _, _, filenames = get_directory_details(directory)
#     print(f"Filenames in {directory}:")
#     print(filenames)
#     print()

