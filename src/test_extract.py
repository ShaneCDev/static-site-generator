import unittest
from extract_title import extract_title


class TestExtract(unittest.TestCase):
    def test_header_return(self):
        markdown = '# Header 1'
        self.assertEqual('Header 1', extract_title(markdown))
    
    def test_header_trailing_whitespace(self):
        markdown = '# Header 1 '
        self.assertEqual('Header 1', extract_title(markdown))

    def test_invalid_header(self):
        markdown = '## Heading 2'
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_leading_whitespace(self):
        markdown = ' # Header with leading whitespace'
        with self.assertRaises(Exception):
            extract_title(markdown)

if __name__ == "__main__":
    unittest.main()