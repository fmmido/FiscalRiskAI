from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch

class RiskAnalyzer:
    def __init__(self, model_name="mistralai/Mistral-7B-Instruct-v0.1"):
        """
        Initialize the LLM model.
        Uses Mistral for efficiency; change to "meta-llama/Llama-2-7b-chat-hf" if desired.
        """
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            device_map="auto" if torch.cuda.is_available() else None
        )
        self.generator = pipeline(
            "text-generation",
            model=self.model,
            tokenizer=self.tokenizer,
            max_length=512,
            do_sample=True,
            temperature=0.7
        )

    def predict_risks(self, budget_text):
        """
        Analyze the text and predict risks.
        """
        prompt = f"""
        You are a financial economics expert. Analyze the following data from the Egyptian public budget:
        {budget_text[:2000]}  # Limit length to avoid memory overflow

        Respond in Arabic:
        1. Debt-to-GDP ratio (estimate).
        2. Liquidity risks (high/medium/low) and reason.
        3. Recommendations to reduce risks.
        """
        response = self.generator(prompt)[0]['generated_text']
        return response.split("Respond in Arabic:")[-1].strip()  # Extract the answer

# Example usage
if __name__ == "__main__":
    analyzer = RiskAnalyzer()
    sample_text = "Revenues: 1000 billion EGP, Expenses: 1200 billion, Debt: 5000 billion."
    risks = analyzer.predict_risks(sample_text)
    print(risks)