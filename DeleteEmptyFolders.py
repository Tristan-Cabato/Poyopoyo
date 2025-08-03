import os
import shutil

def delete_empty_folders(directory):
    for root, dirs, files in os.walk(directory, topdown=False):
        for dir_name in dirs:
            folder_path = os.path.join(root, dir_name)
            try:
                if not os.listdir(folder_path):  # Check if the folder is empty
                    print(f"Deleting empty folder: {folder_path}")
                    shutil.rmtree(folder_path)  # Delete the empty folder
            except Exception as e:
                print(f"Error deleting {folder_path}: {e}")

if __name__ == "__main__":
    target_directory = r"C:\Users\Tristan James Cabato\Desktop\3dmigoto [Genshin]\Other skins"  # Replace with your target directory
    delete_empty_folders(target_directory)