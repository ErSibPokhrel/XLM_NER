def parse_conll(filepath):
    tokens = []
    tags = []
    sentences = []
    sentence_tags = []

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:  # end of sentence
                if tokens:
                    sentences.append(tokens)
                    sentence_tags.append(tags)
                    tokens = []
                    tags = []
            else:
                parts = line.split()
                token, tag = parts[0], parts[-1]
                tokens.append(token)
                tags.append(tag)

    return sentences, sentence_tags


def build_dataset():
    train_file = r"C:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\train.conll"
    valid_file = r"C:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\valid.conll"
    test_file = r"C:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\test.conll"

    train_tokens, train_tags = parse_conll(train_file)
    valid_tokens, valid_tags = parse_conll(valid_file)
    test_tokens, test_tags = parse_conll(test_file)

    # 🔹 HERE: change "tags" -> "ner_tags"
    return {
        "train": {"tokens": train_tokens, "ner_tags": train_tags},
        "validation": {"tokens": valid_tokens, "ner_tags": valid_tags},
        "test": {"tokens": test_tokens, "ner_tags": test_tags},
    }


if __name__ == "__main__":
    dataset = build_dataset()
    print("Dataset loaded successfully!")
    print("Train size:", len(dataset["train"]["tokens"]))
    print("Validation size:", len(dataset["validation"]["tokens"]))
    print("Test size:", len(dataset["test"]["tokens"]))

    import pickle

    # Save dataset to file for later use
    with open("dataset.pkl", "wb") as f:
        pickle.dump(dataset, f)

    print("Dataset saved as dataset.pkl")
