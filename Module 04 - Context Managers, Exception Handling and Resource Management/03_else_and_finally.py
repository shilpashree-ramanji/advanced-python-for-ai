
documents = [
    {"name": "RAG_Guide.pdf", "pages": "50"},
    {"name": "ML_Guide.pdf", "pages": "invalid"},
    {"name": "Python_Guide.pdf", "pages": "0"},
    {"name": "AI_Guide.pdf", "pages": "30"}
]

for document in documents:

    print("\n----------------------------")

    try:
        print("Opening:", document["name"])

        pages = int(document["pages"])

        result = 100 / pages

    except ValueError:
        print("ERROR: Invalid page count")

    except ZeroDivisionError:
        print("ERROR: Cannot divide by zero")

    except KeyError:
        print("ERROR: Document information missing")

    else:
        print("SUCCESS: Document processed")
        print("Result:", result)

    finally:
        print("CLEANUP: Processing attempt completed")
