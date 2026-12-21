import inspect

def document_generator():
    yield "doc1.pdf"
    yield "doc2.pdf"
    yield "doc3.pdf"


documents = document_generator()

print(inspect.getgeneratorstate(documents))

print(next(documents))
print(inspect.getgeneratorstate(documents))

print(next(documents))
print(inspect.getgeneratorstate(documents))

print(next(documents))

try:
    next(documents)
except StopIteration:
    pass

print(inspect.getgeneratorstate(documents))


def number_receiver():
    received = yield "Ready to receive"

    yield f"Received: {received}"


gen = number_receiver()

print(next(gen))
print(gen.send(100))