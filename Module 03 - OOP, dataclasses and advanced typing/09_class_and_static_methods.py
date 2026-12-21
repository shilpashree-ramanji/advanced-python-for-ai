
class EmbeddingModel:

    # Class variable
    provider = "OpenAI"

    # Constructor
    def __init__(self, model_name, dimension):
        self.model_name = model_name
        self.dimension = dimension

    # Instance method
    def display_model(self):
        return (
            f"Provider: {EmbeddingModel.provider}\n"
            f"Model Name: {self.model_name}\n"
            f"Dimension: {self.dimension}"
        )

    # Class method to update class variable
    @classmethod
    def change_provider(cls, new_provider):
        cls.provider = new_provider
        print(f"Provider changed to: {cls.provider}")

    # Class method - alternate constructor
    @classmethod
    def create_default_model(cls):
        return cls("text-embedding-3-small", 1536)

    # Static method - utility function
    @staticmethod
    def validate_dimension(dimension):

        if dimension <= 0:
            return False

        return True


# ---------------------------------
# 1. Create an object
# ---------------------------------

model1 = EmbeddingModel("text-embedding-3-large", 3072)

print("1. INSTANCE METHOD")
print(model1.display_model())


# ---------------------------------
# 2. Change provider using class method
# ---------------------------------

print("\n2. CLASS METHOD")

EmbeddingModel.change_provider("Azure OpenAI")

print("Current provider:", EmbeddingModel.provider)


# ---------------------------------
# 3. Create default model
# ---------------------------------

print("\n3. ALTERNATE CONSTRUCTOR")

model2 = EmbeddingModel.create_default_model()

print(model2.display_model())


# ---------------------------------
# 4. Validate dimensions using static method
# ---------------------------------

print("\n4. STATIC METHOD")

print("Dimension 1536:", EmbeddingModel.validate_dimension(1536))

print("Dimension -100:", EmbeddingModel.validate_dimension(-100))

print("Dimension 0:", EmbeddingModel.validate_dimension(0))


# ---------------------------------
# 5. Create another object
# ---------------------------------

print("\n5. MULTIPLE OBJECTS")

model3 = EmbeddingModel("custom-embedding-model", 768)

print(model3.display_model())
