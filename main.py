from src.data_fetcher import DataFetcher
from src.analyzer import RiskAnalyzer
from src.report_generator import ReportGenerator

def main():
    # 1. Fetch data
    fetcher = DataFetcher()
    budget_data = fetcher.fetch_budget_data("data/budget.pdf")  # Or URL

    # 2. Analyze
    analyzer = RiskAnalyzer()
    risks = analyzer.predict_risks(budget_data)

    # 3. Generate report
    generator = ReportGenerator("fiscal_risk_report.pdf")
    generator.generate_report(risks)

    print("Done! Check the report in fiscal_risk_report.pdf")

if __name__ == "__main__":
    main()