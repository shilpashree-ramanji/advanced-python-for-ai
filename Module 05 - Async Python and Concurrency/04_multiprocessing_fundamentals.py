import multiprocessing
import time

def process_document(document_id):
    print(
        f"Process {multiprocessing.current_process().name} "
        f"is processing document {document_id} "
    )

    time.sleep(2)

    print(f"Document {document_id} completed...")

if __name__ == "__main__":

    start = time.time()

    processes = []

    for document_id in range (1,5):
        process = multiprocessing.Process(
            target = process_document,
            args = (document_id, )
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    print("Total time : ", round(time.time() - start, 2))
