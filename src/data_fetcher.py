import requests
from bs4 import BeautifulSoup
import PyPDF2
import pandas as pd
import os

class DataFetcher:
    def __init__(self):
        self.base_url = "https://mof.gov.eg/"
        self.data_dir = "data/"
        os.makedirs(self.data_dir, exist_ok=True)

    def fetch_budget_data(self, url_or_file):
        """
        Fetch budget data from URL or local file.
        Support for PDF and HTML.
        """
        if url_or_file.startswith('http'):
            # Fetch from web
            response = requests.get(url_or_file)
            if 'pdf' in url_or_file.lower():
                with open(f"{self.data_dir}budget.pdf", 'wb') as f:
                    f.write(response.content)
                return self.extract_pdf_text(f"{self.data_dir}budget.pdf")
            else:
                soup = BeautifulSoup(response.text, 'html.parser')
                # Extract tables or text (simple example)
                tables = pd.read_html(response.text)
                return tables[0] if tables else soup.get_text()
        else:
            # Read local file
            return self.extract_pdf_text(url_or_file)

    def extract_pdf_text(self, pdf_path):
        """Extract text from PDF."""
        text = ""
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text

# Example usage
if __name__ == "__main__":
    fetcher = DataFetcher()
    # Change URL to a real link from the ministry site
    data = fetcher.fetch_budget_data("https://mof.gov.eg/arabic/reports/budget.pdf")  # Example
    print(data[:500])  # Print first 500 characters