import os
from block import markdown_to_html_node
from extract_title import extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    c_file = open(from_path, "r")
    content = c_file.read()
    c_file.close()


    t_file = open(template_path, "r")
    template = t_file.read()
    t_file.close()


    converted = markdown_to_html_node(content).to_html()
    title = extract_title(content)

    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", converted)
    template = template.replace('href="/', 'href="' + basepath)
    template = template.replace('src="/', 'src="' + basepath)

    dest_dir = os.path.dirname(dest_path)
    os.makedirs(dest_dir, exist_ok=True)

    complete_template = open(dest_path, "w")
    complete_template.write(template)
    complete_template.close()


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for root, dirs, files in os.walk(dir_path_content):
        for file in files:
            print(f"Found file: {file} in {root}")
            if file.endswith(".md"):
                content_file_path = os.path.join(root, file)
                relative_path = os.path.relpath(content_file_path, dir_path_content)
                dest_file_path = os.path.join(dest_dir_path, relative_path)
                dest_file_path = os.path.splitext(dest_file_path)[0] + ".html"
                generate_page(content_file_path, template_path, dest_file_path, basepath)