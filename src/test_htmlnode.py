import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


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


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, World!")
        self.assertEqual(node.to_html(), "<p>Hello, World!</p>")
    
    def test_leaf_no_tag(self):
        node = LeafNode(None, "hello")
        self.assertEqual(node.to_html(), "hello")

    def test_leaf_no_value(self):
        node = LeafNode("p", "")
        with self.assertRaises(ValueError):
            node.to_html()


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")
    
    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>"
            )
    
    def test_to_html_many_nested_nodes(self):
        # 1 create the inner leaf node
        inner_leaf = LeafNode("b", "bold nested text")

        # 2 Put it inside a nested parent
        inner_parent = ParentNode("span", [inner_leaf])

        # 3 Create a new leaf node that will sit next to our nested parent
        sibling_leaf = LeafNode("i", "italic sibling text")

        # 4 Put both nested parents and sibling into the main outer parent
        outer_parent = ParentNode("div", [inner_parent, sibling_leaf])

        # Expectation: <div><span><b>bold nested text</b></span><i>italic sibling text</i></div>
        expected_html = "<div><span><b>bold nested text</b></span><i>italic sibling text</i></div>"

        self.assertEqual(outer_parent.to_html(), expected_html)


if __name__ == "__main__":
    unittest.main()