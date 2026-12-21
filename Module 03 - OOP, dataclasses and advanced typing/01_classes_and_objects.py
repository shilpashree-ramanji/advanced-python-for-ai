class document:

    def __init__(self, doc_id, doc_name, content):
        self.doc_id = doc_id
        self.doc_name = doc_name
        self.content = content

    def display_doc(self):
        print(f"Document Id : {self.doc_id}")
        print(f"Documanet Nmae : {self.doc_name}")
        print(f"Document Conatins : {self.content}")

# Creating objects
doc_1 = document(
    101,
    "AI_Guide.pdf",
    "Complete Roadmap to AI engineer"
)

doc_2 = document (
    102,
    "Python_Guide.pdf",
    "Complete Roadmap to Python Developer"
)

doc_3 = document(
    103,
    "Ml_Guide.pdf",
    "Complete Roadmap to ML engineer"
)
print("****" * 20)
# Accessing the Object methods
doc_1.display_doc()
print("\n")
doc_2.display_doc()
print("\n")
doc_3.display_doc()
print("****" * 20)


class EmbeddingModel:

    def __init__(self, model_name, provider, embedding_dimension):
        self.model_name = model_name
        self.provider = provider
        self.embedding_dimension = embedding_dimension

    def display_model_info(self):
        print("\n")
        print(f"Model : {self.model_name}")
        print(f"provider : {self.provider}")
        print(f"Dimensions : {self.embedding_dimension}")

# creating the objects

model_1 = EmbeddingModel(
    "text-embedding-3-small",
    "OpenAI",
    1536
)

model_2 = EmbeddingModel (
    "text-embedding-3-large", 
    "OpenAI", 
    3072
)

# Accessing the Objects

model_1.display_model_info()
model_2.display_model_info()