import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type == TextType.TEXT:
            parts = old_node.text.split(delimiter)
            if len(parts) % 2 == 0:
                raise ValueError("invalid markdown: formatted section not closed")
            for i, part in enumerate(parts):
                if part == "":
                    continue
                if i % 2 == 0:
                    new_nodes.append(TextNode(part, TextType.TEXT, old_node.url))
                else:
                    new_nodes.append(TextNode(part, text_type, old_node.url))
        else:
            new_nodes.append(old_node)
    return new_nodes

def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):    
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        delimiter = extract_markdown_links(old_node.text)
        original_text = old_node.text

        if len(delimiter) == 0:
            new_nodes.append(old_node)
            continue
        
        for link in delimiter:
            link_text = link[0]
            link_url = link[1]

            markdown_string = f"[{link_text}]({link_url})"

            sections = original_text.split(markdown_string, 1)

            # Append the text before the link (sections[0]) if not empty
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))

            # Append the link node
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))

            # Update original_text to be the part after the link (sections[1])
            # so the next loop iteration splits on the remainder
            
            original_text = sections[1]
        
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        
        delimiter = extract_markdown_images(old_node.text)
        original_text = old_node.text

        if len(delimiter) == 0:
            new_nodes.append(old_node)
            continue
            
        for image in delimiter:
            image_text = image[0]
            image_url = image[1]

            markdown_string = f"![{image_text}]({image_url})"

            sections = original_text.split(markdown_string, 1)

            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            
            new_nodes.append(TextNode(image_text, TextType.IMAGE, image_url))

            original_text = sections[1]
        
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    node_list = [node]

    node_list = split_nodes_delimiter(node_list, "**", TextType.BOLD)
    node_list = split_nodes_delimiter(node_list, "_", TextType.ITALIC)
    node_list = split_nodes_delimiter(node_list, "`", TextType.CODE)
    node_list = split_nodes_image(node_list)
    node_list = split_nodes_link(node_list)

    return node_list
