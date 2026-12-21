class documents:

    application_name = "AI_RAG_PIPELINE"
    supported_format = ["pdf", "docx", "txt"]

    def __init__(self, doc_id, doc_name):
        self.doc_id = doc_id
        self.doc_name = doc_name

    def display_docs(self):
        print(f"Application Name : {self.application_name}")
        print(f"Supported FOrmarts : {self.supported_format }")
        print(f"Document ID is : {self.doc_id}")
        print(f"Document Name is : {self.doc_name}")

doc_1 = documents(101, "AI.pdf")
doc_2 = documents(102, "ML.pdf")

doc_1.display_docs()
doc_2.display_docs()


class EmbeddingModel:
    provider = "OpenAI"
    supported_dimensions = [1536, 3072]

    def __init__(self,model, dimension):
        self.model = model
        self.dimension = dimension

    def display_info(self):
        print(f"Provider : {self.provider}")
        print(f"Model : {self.model}")
        print(f"Dimension : {self.dimension}")
        print(f"Supported Dimensions. :{self.supported_dimensions}")

model_1 = EmbeddingModel(
    "text-embedding-3-small",
    1536
)

model_2 = EmbeddingModel(
    "text-embedding-3-large",
    3072
)

model_1.display_info()
model_2.display_info()