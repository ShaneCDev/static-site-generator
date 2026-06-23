import os
from block import markdown_to_html_node
from htmlnode import ParentNode
from extract_title import extract_title
from copystatic import copy_files_recursive

def generate_page(from_path, template_path, dest_path):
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

    dest_dir = os.path.dirname(dest_path)
    os.makedirs(dest_dir, exist_ok=True)

    complete_template = open(dest_path, "w")
    complete_template.write(template)
    complete_template.close()
