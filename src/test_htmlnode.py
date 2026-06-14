import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            tag="p",
            value="Hello world",
            props={"class": "primary", "id": "main"}
        )

        self.assertEqual(
            node.props_to_html(),
            ' class="primary" id="main"'
        )

    def test_props_to_html_none(self):
        node = HTMLNode(tag="p", value="Hello", props=None)
        self.assertEqual(node.props_to_html(), "")
    
    def test_repr(self):
        node = HTMLNode(tag="p", value="Hello", children=None, props=None)
        self.assertEqual(node.__repr__(), f'HTMLNode({node.tag}, {node.value}, {node.children}, {node.props})')


if __name__ == "__main__":
    unittest.main()