class EmbeddingConfiguration:

    def __init__(self, model_name, api_key):
        self.model_name = model_name
        self.__api_key = api_key

    def get_api_key(self):
        print(f"API Key is : {self.__api_key}")
        return self.__api_key

    def update_api_key(self, new_key):
        self.__api_key = new_key

model = EmbeddingConfiguration(
    "text-embedding-3-small",
    "test-key-123"
)

print("Initial API Key:", model.get_api_key())

# Updating API key
model.update_api_key("test-key-456")

print("Updated API Key:", model.get_api_key())

# Trying direct access
try:
    print(model.__api_key)
except AttributeError as error:
    print("Error:", error)