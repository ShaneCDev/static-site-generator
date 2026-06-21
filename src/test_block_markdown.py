import unittest
from block_markdown import markdown_to_blocks
from block import BlockType, block_to_block_type, markdown_to_html_node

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
    
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>"
        )
    
    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""     
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>"
        )

    def test_heading(self):
        md = '# This is a heading'
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>This is a heading</h1></div>"
        )
    
    def test_quote(self):
        md = """
> line one
> line two
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>line one line two</blockquote></div>"
        )

    def test_ul(self):
        md = """
- list item
- list item
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>list item</li><li>list item</li></ul></div>"
        )
    
    def test_ol(self):
        md = """
1. first item
2. second item
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first item</li><li>second item</li></ol></div>"
        )


if __name__ == "__main__":
    unittest.main()