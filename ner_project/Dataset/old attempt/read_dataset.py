import json
from pathlib import Path

# 1️⃣ Set up paths
script_dir = Path(__file__).parent
file_path = script_dir / "EverestNER-train-bio.txt"  # Your input dataset file

# 2️⃣ Load dataset from file
sentences = []
current_sentence = []

with open(file_path, "r", encoding="utf-8") as f:
    for line_number, line in enumerate(f, 1):
        line = line.strip()
        if line == "":
            if current_sentence:
                sentences.append(current_sentence)
                current_sentence = []
        else:
            parts = line.split()
            if len(parts) < 2:
                print(f"Warning: Line {line_number} doesn't have enough parts: {line}")
                continue
            token, tag = parts[0], parts[-1]
            current_sentence.append((token, tag))

    # Add last sentence if any
    if current_sentence:
        sentences.append(current_sentence)

# 3️⃣ Print stats
total_sentences = len(sentences)
total_tokens = sum(len(s) for s in sentences)
print(f"Total sentences: {total_sentences}")
print(f"Total tokens: {total_tokens}")

# 4️⃣ Show first 5 sentences for verification
print("\nFirst 5 sentences:")
for i, sent in enumerate(sentences[:5], 1):
    tokens = [t for t, _ in sent]
    tags = [tag for _, tag in sent]
    print(f"Sentence {i}:")
    print("Tokens:", tokens)
    print("Tags:", tags)
    print()

# 5️⃣ Convert to JSON format
data = [{"tokens": [t for t, _ in sent], "ner_tags": [tag for _, tag in sent]} for sent in sentences]

# 6️⃣ Save JSON output
output_json = script_dir / "dataset_output.json"
with open(output_json, "w", encoding="utf-8") as f_json:
    json.dump(data, f_json, ensure_ascii=False, indent=2)
print(f"✅ Dataset saved as JSON to: {output_json}")

# 7️⃣ (Optional) Save original BIO format back to a .txt file
output_txt = script_dir / "dataset_output.txt"
with open(output_txt, "w", encoding="utf-8") as f_txt:
    for sent in sentences:
        for token, tag in sent:
            f_txt.write(f"{token} {tag}\n")
        f_txt.write("\n")
print(f"✅ Dataset saved as BIO text to: {output_txt}")
