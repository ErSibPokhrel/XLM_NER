from transformers import AutoTokenizer, AutoModelForTokenClassification, TrainingArguments, Trainer
from datasets import load_from_disk
import pickle

# ----------------------------
# Load tokenized dataset
# ----------------------------
with open("ner_xlm_roberta/tokenized_dataset.pkl", "rb") as f:
 tokenized_datasets = pickle.load(f)

# Load label list from dataset
label_list = tokenized_datasets["train"].features["ner_tags"].feature.names
num_labels = len(label_list)

# ----------------------------
# Load model + tokenizer
# ----------------------------
model_name = "xlm-roberta-base"  # You can also try "xlm-roberta-large"
tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForTokenClassification.from_pretrained(
    model_name, num_labels=num_labels
)

# ----------------------------
# Define training arguments
# ----------------------------
training_args = TrainingArguments(
    output_dir="./results",
    evaluation_strategy="epoch",
    save_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    num_train_epochs=3,
    weight_decay=0.01,
    logging_dir="./logs",
    logging_steps=50,
)

# ----------------------------
# Define Trainer
# ----------------------------
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets["train"],
    eval_dataset=tokenized_datasets["validation"],
    tokenizer=tokenizer,
)

# ----------------------------
# Train model
# ----------------------------
trainer.train()

# Save final model
trainer.save_model("./ner_model")
tokenizer.save_pretrained("./ner_model")
print("✅ Training completed and model saved in ./ner_model")
