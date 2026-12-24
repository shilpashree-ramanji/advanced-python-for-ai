
documents = [
    {"name": "Doc1.pdf", "pages": "20"},
    {"name": "Doc2.pdf", "pages": "invalid"},
    {"name": "Doc3.pdf"},
    {"name": "Doc4.pdf", "pages": "0"},
    {"name": "Doc5.pdf", "pages": "30"}
]

for document in documents:

    try:
        name = document["name"]
        pages = int(document["pages"])

        result = 100 / pages

        print(f"{name}: {result}")

    except (ValueError, TypeError) as error:
        print("Invalid data:", error)

    except LookupError as error:
        print("Lookup problem:", error)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except Exception as error:
        print("Unexpected error:", error)
