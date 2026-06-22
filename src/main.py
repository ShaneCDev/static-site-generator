import os, shutil
from textnode import TextNode, TextType
from copystatic import copy_files_recursive


def main():
    static_path = './static'
    public_path = './public'

    if os.path.isdir(public_path):
        shutil.rmtree(public_path)
    
    copy_files_recursive(static_path, public_path)

if __name__ == '__main__':
    main()