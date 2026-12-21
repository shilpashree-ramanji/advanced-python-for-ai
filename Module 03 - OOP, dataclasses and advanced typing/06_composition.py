class DocumentLoader:

    def load_document(self):
        print("Loading document....")

class TextChunker:

    def split_text(self):
        print("Splitting document into chunks....")

class EmbeddingGenerator:

    def generate_embeddings(self):
        print("Generating embeddings...")

class VectorStore:

    def store_embeddings(self):
        print("Storing embeddings in vector database..")


class RAGPipeline:

    def __init__(self):
        self.loader = DocumentLoader()
        self.chunker = TextChunker()
        self.embedding = EmbeddingGenerator()
        self.vector_store = VectorStore()

    def run_pipeline(self):
        self.loader.load_document()
        self.chunker.split_text()
        self.embedding.generate_embeddings()
        self.vector_store.store_embeddings()

pipeline = RAGPipeline()

pipeline.run_pipeline()