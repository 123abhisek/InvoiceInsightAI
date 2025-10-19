from src.pdf_reader import extract_text
from src.llm_extractor import extract_json_from_text
from src.utils import clean_text, save_json

pdf_path = "data/sample_invoice.pdf"
output_json_path = "outputs/sample_invoice.json"

# Step 1: Extract text (scanned=True if PDF is scanned)
raw_text = extract_text(pdf_path, scanned=True)

# Step 2: Clean text
text = clean_text(raw_text)

# Step 3: Extract JSON via LLM
invoice_json = extract_json_from_text(text)

# Step 4: Save JSON
save_json(invoice_json, output_json_path)

print(f"Invoice extracted and saved to {output_json_path}")
