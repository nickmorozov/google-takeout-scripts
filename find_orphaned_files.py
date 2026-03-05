import os
import sys

def find_orphaned_files(dirname):
    orphaned_images = []
    orphaned_jsons = []

    for root, dirs, files in os.walk(dirname):
        images = set()
        jsons = set()

        # Collect image and JSON file names without extensions
        for file in files:
            if file.endswith('.json'):
                base_name = file[:-5]  # Remove the '.json' extension
                jsons.add(base_name)
            else:
                # Handle multiple dots in filenames
                parts = file.split('.')
                if len(parts) > 2:  # More than one dot
                    base_name = '.'.join(parts[:-1])  # Remove only the last extension
                else:
                    base_name = parts[0]  # Single dot case
                images.add(base_name)

        # Find orphaned images and jsons
        for image in images:
            if image not in jsons:
                orphaned_images.append(os.path.join(root, image))
        
        for json in jsons:
            if json not in images:
                orphaned_jsons.append(os.path.join(root, json + '.json'))
    
    return orphaned_images, orphaned_jsons

if __name__ == '__main__':
    maindir = sys.argv[1]
    
    orphaned_images, orphaned_jsons = find_orphaned_files(maindir)

    print('Orphaned Images:')
    for img in orphaned_images:
        print(img)
    
    print('\nOrphaned JSON files:')
    for json in orphaned_jsons:
        print(json)

