from datasets import load_dataset

# Load your JSON dataset file
dataset = load_dataset("json", data_files="dataset_output.json")["train"]

# Extract unique labels
all_labels = set()
for example in dataset:
    all_labels.update(example["ner_tags"])
label_list = sorted(list(all_labels))
label_to_id = {l: i for i, l in enumerate(label_list)}

print("Labels:", label_list)
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("xlm-roberta-base")

def tokenize_and_align_labels(examples):
    tokenized_inputs = tokenizer(examples["tokens"], truncation=True, is_split_into_words=True)

    labels = []
    for i, label in enumerate(examples["ner_tags"]):
        word_ids = tokenized_inputs.word_ids(batch_index=i)  # Map tokens to word indices
        previous_word_idx = None
        label_ids = []
        for word_idx in word_ids:
            if word_idx is None:
                label_ids.append(-100)  # Special tokens
            elif word_idx != previous_word_idx:
                label_ids.append(label_to_id[label[word_idx]])
            else:
                label_ids.append(-100)
            previous_word_idx = word_idx
        labels.append(label_ids)
    tokenized_inputs["labels"] = labels
    return tokenized_inputs

tokenized_dataset = dataset.map(tokenize_and_align_labels, batched=True)
from transformers import AutoModelForTokenClassification

# Number of unique labels in your dataset
num_labels = len(label_list)

# Load the pretrained XLM-RoBERTa model with token classification head
model = AutoModelForTokenClassification.from_pretrained(
    "xlm-roberta-base",
    num_labels=num_labels
)
