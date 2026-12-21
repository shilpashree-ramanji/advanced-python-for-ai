class Document:

    def __init__(self, doc_id, doc_name):
        self.doc_id = doc_id
        self.doc_name = doc_name

    def display_doc_info(self):
        print(f"Documenr ID is : {self.doc_id}")
        print(f"Document Name is : {self.doc_name}")
        

class PDFDocument(Document):

    def extract_text(self):
        print("Displaying the document information..!!!")

# Creating a child classes

pdf = PDFDocument(
    101,
    "AI_ML.pdf"
)

pdf.extract_text()


## ------------- super()------------

class Document:

    def __init__(self, doc_id, doc_name):
        self.doc_id = doc_id
        self.doc_name = doc_name

    def extract_text(self):
        print("Displaying the document information..!!!")
    

class DOCXDocument(Document):

    def __init__(self,doc_id, doc_name, page_count):
        super().__init__(doc_id, doc_name)
        #super() keyword used here as child class needed additional attributes
        self.page_count = page_count

    def extract_text(self):
        print("Displaying the  DOCX information..!!!")

docx_doc = DOCXDocument(
    1001,
    "docx.pdf",
    100
)

docx_doc.extract_text()

print("-------------------------------------------------------------------------")


class Document:

    def __init__(self, doc_id, doc_name):
        self.doc_id = doc_id
        self.doc_name = doc_name

    def display_info(self):
        print(f"Document ID: {self.doc_id}")
        print(f"Document Name: {self.doc_name}")

    def extract_text(self):
        print("Extracting generic document text...")


class PDFDocument(Document):

    def extract_text(self):
        print("Extracting text from PDF...")


class DOCXDocument(Document):

    def __init__(self, doc_id, doc_name, page_count):
        super().__init__(doc_id, doc_name)
        self.page_count = page_count

    def extract_text(self):
        super().extract_text()
        print("Processing DOCX-specific content...")
        print(f"Page count: {self.page_count}")


pdf = PDFDocument(101, "AI_ML.pdf")

docx = DOCXDocument(102, "Python_Guide.docx", 100)

pdf.display_info()
pdf.extract_text()

print("-" * 40)

docx.display_info()
docx.extract_text()
