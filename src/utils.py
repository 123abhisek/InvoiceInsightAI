import json

def save_json(data, output_path):
    with open(output_path, "w") as f:
        json.dump(data, f, indent=4)

def clean_text(text):
    # Remove unnecessary whitespace and blank lines
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    return "\n".join(lines)
