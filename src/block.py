from enum import Enum
from block_markdown import markdown_to_blocks
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, text_node_to_html_node, TextType
from inline_markdown import text_to_textnodes


class BlockType(Enum):
    PARAGRAPH = 'paragraph'
    HEADING = 'heading'
    CODE = 'code'
    QUOTE = 'quote'
    UNORDERED_LIST = 'unordered_list'
    ORDERED_LIST = 'ordered_list'


def block_to_block_type(block: str) -> BlockType:
    headings = ('# ', '## ', '### ', '#### ', '##### ', '###### ')
    lines = block.split('\n')    

    if block.startswith(headings):
        return BlockType.HEADING
    
    if lines[0] == '```' and lines[-1] == '```':
        return BlockType.CODE

    if block.startswith('>'):
        for line in lines:
            if not line.startswith('>'):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE

    if block.startswith('- '):
        for line in lines:
            if not line.startswith('- '):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST

    if block.startswith('1. '):
        current_number = 1
        for line in lines:
            prefix = f'{current_number}. '
            if not line.startswith(prefix):
                return BlockType.PARAGRAPH
            current_number += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def count_heading_level(block: str) -> int:
    if not block.startswith('#'):
        return 0
    count = 0
    for char in block:
        if char == '#':
            count += 1
        else:
            break
    return count

def text_to_children(text):
    list_of_text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in list_of_text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))
    return html_nodes

def quote_helper(block) -> ParentNode:
    lines = []
    content = block.split('\n')
    for line in content:
        clean = line.strip('> ')
        lines.append(clean)
    result = ' '.join(lines)
    return ParentNode('blockquote', text_to_children(result))

def heading_helper(block) -> ParentNode:
    heading_level = count_heading_level(block)
    content = block[heading_level + 1 :].strip()
    return ParentNode('h' + str(heading_level), text_to_children(content))

def paragraph_helper(block) -> ParentNode:
    content = block.replace('\n', ' ')
    return ParentNode('p', text_to_children(content))

def code_helper(block) -> ParentNode:
    content = block[3:-3]
    content = content.lstrip('\n')
    text_node = TextNode(content, TextType.TEXT)
    converted = text_node_to_html_node(text_node)
    code = ParentNode('code', [converted])
    return ParentNode('pre', [code])

def ul_helper(block) -> ParentNode:
    content = block.split('\n')
    list_item = []
    for line in content:
        clean = line.lstrip('- ')
        list_item.append(ParentNode('li', text_to_children(clean)))
    return ParentNode('ul', list_item)

def ol_helper(block):
    content = block.split('\n')
    list_item = []
    for line in content:
        clean = line.split('. ', 1)[1]
        list_item.append(ParentNode('li', text_to_children(clean)))
    return ParentNode('ol', list_item)

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            parent_node = heading_helper(block)
            block_nodes.append(parent_node)
        elif block_type == BlockType.PARAGRAPH:
            parent_node = paragraph_helper(block)
            block_nodes.append(parent_node)
        elif block_type == BlockType.CODE:
            parent_node = code_helper(block)
            block_nodes.append(parent_node)
        elif block_type == BlockType.QUOTE:
            parent_node = quote_helper(block)
            block_nodes.append(parent_node)
        elif block_type == BlockType.UNORDERED_LIST:
            parent_node = ul_helper(block)
            block_nodes.append(parent_node)
        elif block_type == BlockType.ORDERED_LIST:
            parent_node = ol_helper(block)
            block_nodes.append(parent_node)
    return ParentNode('div', block_nodes)
        

