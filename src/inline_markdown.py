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
            
