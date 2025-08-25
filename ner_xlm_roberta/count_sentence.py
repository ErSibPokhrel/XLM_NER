def count_sentences(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read().strip()
    sentences = text.split("\n\n")
    return len(sentences)

#train_file = "data/EverestNER-train-bio.txt"
train_file = r"c:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\EverestNER-train-bio.txt"

#r"c:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\EverestNER-test-bio.txt"
test_file = r"c:\Users\Er Sib Pokhrel\Desktop\Sibendra\ner_xlm_roberta\data\EverestNER-test-bio.txt"

print("Train sentences:", count_sentences(train_file))
print("Test sentences:", count_sentences(test_file))
