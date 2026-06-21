import unittest
from block_markdown import markdown_to_blocks
from block import BlockType, block_to_block_type

class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_block_to_block_types_heading(self):
        block = '# This is a heading'
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
    
    def test_bad_heading_block(self):
        block = '##No space'
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)
    
    def test_quote_block(self):
        block = '> this is a quote\n> this is also a quote'
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
    
    def test_ordered_list(self):
        block = '1. first item\n2. second item\n3. third item'    
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
    
    def test_unordered_list(self):
        block = '- unordered list\n- second item'
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
    
    def test_broken_ordered_list(self):
        block = '1. first item\n3. skipped a number'    
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()