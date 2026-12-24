
documents = [
    {"name": "AI_Guide.pdf", "pages": "25"},
    {"name": "Python_Guide.pdf", "pages": "invalid"},
    {"name": "ML_Guide.pdf", "pages": "40"},
    {"name": "RAG_Guide.pdf", "pages": "0"},
    {"name": "NLP_Guide.pdf"}
]

for document in documents:

    try:
        name = document["name"]
        pages = int(document["pages"])

        average = 100 / pages

        print(f"{name}: Average = {average}")

    except ValueError:
        print(f"{document['name']}: Invalid page count")

    except ZeroDivisionError:
        print(f"{document['name']}: Page count cannot be zero")

    except KeyError:
        print("Required document information is missing")
