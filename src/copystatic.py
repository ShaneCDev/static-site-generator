import os, shutil

def copy_files_recursive(source, dest):
    if not os.path.isdir(dest):
        os.mkdir(dest)
    
    for name in os.listdir(source):
        full_path_source = os.path.join(source, name)
        full_path_dest = os.path.join(dest, name)
        if os.path.isfile(full_path_source):
            print(f"File (source): {full_path_source}")
            print(f"File (dest): {full_path_dest}")
            shutil.copy(full_path_source, full_path_dest)
        else:
            copy_files_recursive(full_path_source, full_path_dest)
