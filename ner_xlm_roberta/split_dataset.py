import os
from sklearn.model_selection import train_test_split

# Input file (your original BIO dataset)
input_file = r"c:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\EverestNER-train-bio.txt"

# Always save outputs inside ner_xlm_roberta/data/
output_dir = r"c:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data"
os.makedirs(output_dir, exist_ok=True)

train_file = os.path.join(output_dir, "train.conll")
valid_file = os.path.join(output_dir, "valid.conll")
test_file  = os.path.join(output_dir, "test.conll")

# Read sentences from original file
with open(input_file, "r", encoding="utf-8") as f:
    data = f.read().strip()

sentences = data.split("\n\n")  # Split by blank lines

# Split train/valid (90% train, 10% valid)
train_sentences, valid_sentences = train_test_split(sentences, test_size=0.1, random_state=42)

# Write train
with open(train_file, "w", encoding="utf-8") as f:
    f.write("\n\n".join(train_sentences))

# Write valid
with open(valid_file, "w", encoding="utf-8") as f:
    f.write("\n\n".join(valid_sentences))

# Write test from separate test file
with open(r"c:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\EverestNER-test-bio.txt", "r", encoding="utf-8") as f:
    test_data = f.read().strip()

with open(test_file, "w", encoding="utf-8") as f:
    f.write(test_data)

print("✅ Done!")
print("Train sentences:", len(train_sentences))
print("Valid sentences:", len(valid_sentences))
print("Test sentences:", len(test_data.split("\n\n")))
