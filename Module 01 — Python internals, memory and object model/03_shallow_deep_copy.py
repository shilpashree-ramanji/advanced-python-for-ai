import copy

original = {
    "document": "report.pdf",
    "metadata": {
        "status": "raw",
        "source": "SharePoint"
    }
}

# Shallow copy
shallow = copy.copy(original)

# Deep copy
deep = copy.deepcopy(original)

print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)

print("\nIdentity checks:")
print(original is shallow)
print(original["metadata"] is shallow["metadata"])
print(original["metadata"] is deep["metadata"])
# Modify the nested metadata
shallow["metadata"]["status"] = "processed"
deep["metadata"]["source"] = "Azure Blob"

print("\nAfter modifications:")
print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)