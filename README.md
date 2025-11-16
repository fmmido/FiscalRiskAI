# FiscalRiskAI – Public Budget Risk Prediction Platform Using LLM

## Description
FiscalRiskAI is an open-source AI platform that uses Large Language Models (LLM) like Llama or Mistral to analyze Egyptian public budget data from the Ministry of Finance website. The platform predicts liquidity and debt risks and generates automated reports in Arabic.

### Key Features
- **Data Fetching**: Extract budget data from https://mof.gov.eg/ (support for PDF and Excel).
- **AI Analysis**: Use LLM to analyze text and numbers, predict risks (e.g., rising debt-to-GDP ratio).
- **Report Generation**: Create automated PDF reports with charts and recommendations.

### Requirements
- Python 3.8+
- GPU recommended for LLM (if available).

### Installation
1. Clone the repository:
git clone https://github.com/fmmido/FiscalRiskAI.git
cd FiscalRiskAI

2. Install requirements:
pip install -r requirements.txt

3. Run the program:
python main.py


### Usage
- Update `src/data_fetcher.py` with new data links from the ministry website.
- Run `main.py` to fetch data, analyze, and generate the report.

### Model Used
- **Mistral-7B** (or Llama-2-7B) from Hugging Face for efficiency.
- Can be changed in `src/analyzer.py`.

### Limitations
- Depends on the quality of publicly available data.
- For production use, add Hugging Face API keys if needed.

### Contributing
All contributions welcome! Open a Pull Request for new features.

### License
MIT License – see `LICENSE` (add manually).

---

# FiscalRiskAI – Public Budget Risk Prediction Platform Using LLM

## Description
FiscalRiskAI is an open-source AI platform using Large Language Models (LLM) like Llama or Mistral to analyze Egyptian public budget data from the Ministry of Finance website. It predicts liquidity and debt risks and generates automated reports in Arabic.

### Key Features
- **Data Fetching**: Extract budget data from https://mof.gov.eg/ (support for PDF and Excel).
- **AI Analysis**: Use LLM to analyze text and numbers, predict risks (e.g., rising debt-to-GDP ratio).
- **Report Generation**: Create automated PDF reports with charts and recommendations.

(Additional details as above, if you want to expand.)