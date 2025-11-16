from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
import matplotlib.pyplot as plt
import io

class ReportGenerator:
    def __init__(self, output_path="report.pdf"):
        self.output_path = output_path

    def generate_report(self, analysis_text, chart_data=None):
        """
        Generate PDF report.
        """
        doc = SimpleDocTemplate(self.output_path, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []

        # Title
        title = Paragraph("Public Budget Risk Report", styles['Title'])
        story.append(title)
        story.append(Spacer(1, 12))

        # Analysis
        analysis = Paragraph(analysis_text.replace('\n', '<br/>'), styles['Normal'])
        story.append(analysis)
        story.append(Spacer(1, 12))

        # Chart (simple example)
        if chart_data:
            fig, ax = plt.subplots()
            ax.pie(chart_data.values(), labels=chart_data.keys(), autopct='%1.1f%%')
            img_buffer = io.BytesIO()
            fig.savefig(img_buffer, format='png')
            img_buffer.seek(0)
            img = Image(img_buffer, width=400, height=300)
            story.append(img)

        doc.build(story)
        print(f"Report generated: {self.output_path}")

# Example usage
if __name__ == "__main__":
    gen = ReportGenerator()
    sample_analysis = "Debt ratio: 90%. Liquidity risks: High due to revenue deficit."
    chart_data = {'Revenues': 40, 'Expenses': 60}
    gen.generate_report(sample_analysis, chart_data)