import os, shutil
from textnode import TextNode, TextType
from copystatic import copy_files_recursive
from generate import generate_page

def main():
    static_path = './static'
    public_path = './public'

    if os.path.isdir(public_path):
        shutil.rmtree(public_path)
    
    copy_files_recursive(static_path, public_path)
    generate_page('content/index.md', 'template.html', 'public/index.html')

if __name__ == '__main__':
    main()