# Mutable object
documents = ["doc1", "doc2"]
backup = documents

documents.append("doc3")

print("Documents:", documents)
print("Backup:", backup)
print("Same object:", documents is backup)


# Immutable object
score = 100
backup_score = score

score = score + 50

print("Score:", score)
print("Backup score:", backup_score)
print("Same object:", score is backup_score)