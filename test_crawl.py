import unittest
import crawl


class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = crawl.normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_get_h1_from_html(self):
        input_body = """
        <html> 
        <body> 
        <h1>Test Title</h1> 
        </body> 
        </html>
        """
        actual = crawl.get_heading_from_html(input_body)
        expected = "Test Title"
        self.assertEqual(actual, expected)

    def test_get_h2_from_html(self):
        input_body = """
        <html>
        <body>
        <h2>Test With Heading 2</h2>
        body>
        </html>
        """
        actual = crawl.get_heading_from_html(input_body)
        expected = "Test With Heading 2"
        self.assertEqual(actual, expected)

    def test_get_no_heading_from_html(self):
        input_body = """
        <html> 
        <body>
        </body>
        </html>
        """
        actual = crawl.get_heading_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    
    def test_get_first_paragraph_from_html_main(self):
        input_body = """
        <html><body>
        <p>Outside paragraph.</p>
        <main>
        <h2>Section Title</h2>
        <p>Main paragraph.</p>
        <p>Other main paragraph.</p>
        </main>
        </body></html>
        """
        actual = crawl.get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)


    def test_get_first_paragraph_from_html_p(self):
        input_body = """
        <html><body>
        <p>Outside paragraph.</p>
        <p>Main paragraph.</p>
        </body></html>
        """
        actual = crawl.get_first_paragraph_from_html(input_body)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_none(self):
        input_body = """
        <html><body>
        </body></html>
        """
        actual = crawl.get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)



if __name__ == "__main__":
    unittest.main()
