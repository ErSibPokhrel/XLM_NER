import pickle
from datasets import Dataset, DatasetDict
from transformers import XLMRobertaTokenizerFast

# Load dataset.pkl
with open("dataset.pkl", "rb") as f:
    raw_data = pickle.load(f)

print("✅ Raw dataset loaded!")

# Convert plain dict -> HuggingFace DatasetDict
dataset = DatasetDict({
    "train": Dataset.from_dict(raw_data["train"]),
    "validation": Dataset.from_dict(raw_data["validation"]),
    "test": Dataset.from_dict(raw_data["test"])
})

print("✅ Converted to HuggingFace DatasetDict")
print(dataset)

# Load tokenizer
tokenizer = XLMRobertaTokenizerFast.from_pretrained("xlm-roberta-base")

# Function to tokenize and align labels
def tokenize_and_align_labels(examples):
    tokenized_inputs = tokenizer(
        examples["tokens"],
        truncation=True,
        is_split_into_words=True,
        padding="max_length",
        max_length=128
    )

    labels = []
    for i, label in enumerate(examples["ner_tags"]):
        word_ids = tokenized_inputs.word_ids(batch_index=i)
        previous_word_idx = None
        label_ids = []
        for word_idx in word_ids:
            if word_idx is None:
                label_ids.append(-100)
            elif word_idx != previous_word_idx:
                label_ids.append(label[word_idx])
            else:
                label_ids.append(-100)
            previous_word_idx = word_idx
        labels.append(label_ids)

    tokenized_inputs["labels"] = labels
    return tokenized_inputs

# Tokenize all splits
tokenized_dataset = dataset.map(tokenize_and_align_labels, batched=True)

print("✅ Dataset tokenized successfully!")
print(tokenized_dataset)

# Save tokenized dataset
with open("ner_xlm_roberta/tokenized_dataset.pkl", "wb") as f:
    pickle.dump(tokenized_dataset, f)

print("✅ Tokenized dataset saved to ner_xlm_roberta/tokenized_dataset.pkl")
