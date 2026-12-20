
import inspect

def process_document(document_id):
    status = "processing"
    result = {
        "id": document_id,
        "status": status
    }

    print("Local variables:", locals())

    return result


output = process_document("doc-101")

print("Returned object:", output)


def process_request():
    request_id = "REQ-101"

    frame = inspect.currentframe()

    print("Function name:", frame.f_code.co_name)
    print("Local variables:", frame.f_locals)


process_request()