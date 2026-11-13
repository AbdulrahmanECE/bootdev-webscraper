import unittest
import crawl


class TestCrawl(unittest.TestCase):
    def test_get_images_from_html_absolute(self):
            input_url = "https://crawler-test.com"
            input_body = """
            <html><body>
            <img src="https://crawler-test.com/logo.png" alt="Logo">
            </body></html>
            """
            actual = crawl.get_images_from_html(input_body, input_url)
            expected = ["https://crawler-test.com/logo.png"]
            self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = """
        <html><body>
        <img src="/logo.png" alt="Logo">
        <img src="/lego.png" alt="Lego">
        <img src="/21cars!.png" alt="Meme">
        </body></html>
        """
        actual = crawl.get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png",
                    "https://crawler-test.com/lego.png",
                    "https://crawler-test.com/21cars!.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_none(self):
                input_url = "https://crawler-test.com"
                input_body = """
                <html><body>
                <img IMAGE alt="Logo">
                <img src="" alt="">
                </body></html>
                """
                actual = crawl.get_images_from_html(input_body, input_url)
                expected = []
                self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = """
        <html><body>
        <a href="https://crawler-test.com"><span>Boot.dev</span> 
        </a></body></html>
        """
        actual = crawl.get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = """
        <html><body>
        <a href="/about">About</a>        
        <a href="contact.html">Contact</a>  
        <a href="/finance/pricing.txt">Pricing</a> 
        </a></body></html>
        """
        actual = crawl.get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/about",
                    "https://crawler-test.com/contact.html", 
                    "https://crawler-test.com/finance/pricing.txt"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_none(self):
        input_url = "https://crawler-test.com"
        input_body = """
        <html><body>
        <a>Click Here</a> 
        <a href=""</a>
        </body></html>
        """
        actual = crawl.get_urls_from_html(input_body, input_url)
        expected = []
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

    def test_normalize_url(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = crawl.normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    
if __name__ == "__main__":
    unittest.main()
