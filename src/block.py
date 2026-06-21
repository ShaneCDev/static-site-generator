from enum import Enum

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