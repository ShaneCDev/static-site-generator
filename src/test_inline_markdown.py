import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_code(self):
        node = TextNode("text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT)
            ],
        )
    
    def test_bold(self):
        node = TextNode("text with a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("text with a ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" word", TextType.TEXT)
            ]
        )

    def text_italic(self):
        node = TextNode("text with a _italic_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(
            new_nodes,
            [
                TextNode("text with a ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word", TextType.TEXT)
            ]
        )
    
    def test_delimiter_at_start(self):
        node = TextNode("`code` then text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("code", TextType.CODE),
                TextNode(" then text", TextType.TEXT)
            ]
        )

    def test_multiple_sections(self):
        node = TextNode("`a` middle `b` end", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("a", TextType.CODE),
                TextNode(" middle ", TextType.TEXT),
                TextNode("b", TextType.CODE),
                TextNode(" end", TextType.TEXT)
            ]
        )


class TestMarkdownExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)
    
    def test_extract_markdown_images_not_equal(self):
        matches = extract_markdown_images(
            "This is text with an (https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertNotEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_extract_markdown_links_not_equal(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev] and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertNotEqual([("to boot dev", "https:www.//boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_images_and_links_dont_bleed(self):
        text = "Here is ![an image](https://example.com/img.png) and [a link](https://example.com)"

        image_matches = extract_markdown_images(text)
        link_matches = extract_markdown_links(text)

        self.assertListEqual([("an image", "https://example.com/img.png")], image_matches)
        self.assertListEqual([("a link", "https://example.com")], link_matches) 

    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "![cat](https://example.com/cat.png) and a ![dog](https://example.com/dog.png)"
        )
        self.assertListEqual(
            [("cat", "https://example.com/cat.png"), ("dog", "https://example.com/dog.png")],
            matches
        )
    
    def test_extract_image_empty_alt(self):
        matches = extract_markdown_images(
            "![](https://example.com/img.png)"
        )
        self.assertListEqual([("", "https://example.com/img.png")], matches)
    
    def test_extract_links_none(self):
        matches = extract_markdown_links(
            "This is just plain text with no link"
        )
        self.assertEqual([], matches)
    
    def test_extract_multiple_links(self):
        matches = extract_markdown_links(
            "[boot dev](https://www.boot.dev) and [youtube](https://www.youtube.com)"
        )
        self.assertListEqual(
            [("boot dev", "https://www.boot.dev"), ("youtube", "https://www.youtube.com")],
            matches
        )


class TestSplitNodesImageAndLink(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://example.com/img.png) and another ![second image](https://example.com/img2.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://example.com/img.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://example.com/img2.png"
                ),
            ],
            new_nodes
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [youtube](https://youtube.com) and a second link [boot dev](https://boot.dev)",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("youtube", TextType.LINK, "https://youtube.com"),
                TextNode(" and a second link ", TextType.TEXT),
                TextNode("boot dev", TextType.LINK, "https://boot.dev"),
            ],
            new_nodes
        )

class TestTextToTextNode(unittest.TestCase):
    def test_all_in_one(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            result
        )
    
    def test_plain_text(self):
        text = "Hello world"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("Hello world", TextType.TEXT)
            ],
            result
        )
    
    def test_empty_input(self):
        text = ""
        result = text_to_textnodes(text)
        self.assertListEqual([], result)
    

    def test_multiple_of_same_type(self):
        text = "This is **bold** and this is also **bold**"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" and this is also ", TextType.TEXT),
                TextNode("bold", TextType.BOLD)
            ],
            result
        )



if __name__ == "__main__":
    unittest.main()