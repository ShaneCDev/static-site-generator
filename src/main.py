import os, shutil, sys
from copystatic import copy_files_recursive
from generate import generate_pages_recursive

def main():
    static_path = './static'
    docs_path = './docs'

    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = '/'

    if os.path.isdir(docs_path):
        shutil.rmtree(docs_path)
    
    copy_files_recursive(static_path, docs_path)
    print('Generating pages...')
    generate_pages_recursive('./content', 'template.html', docs_path, basepath)
    print('Generation complete')


if __name__ == '__main__':
    main()