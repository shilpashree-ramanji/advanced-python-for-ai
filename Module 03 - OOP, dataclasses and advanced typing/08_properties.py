class EmbeddingModel:

    def __init__(self, model_name, dimension):
        self.model_name = model_name
        self.dimension = dimension

    @property
    def dimension(self):
        print("Getting embedding dimensions")
        return self.dimension

    @dimension.setter
    def dimension(self, value):
        print("Validating embedding dimensions")

        if value <= 0:
            raise ValueError("Dimension must be positive")
        

        self.dimension = value

model = EmbeddingModel("text-embedding-model", 1536)
print("Dimensions : ", model.dimension)



    