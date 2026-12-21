class Document:

    def process(self):
        print("Displaying the information...!!!")

class PDFDoc(Document):

    def process(self):
        print("DIsplaying the PDF information...!!")

class DOCXDoc(Document):

    def process(self):
        print("Displaying the DOCX Information...!!!")

class TEXTDoc(Document):

    def process(self):
        print("Displaying the TEXT Information....!!!")

pdf_doc = PDFDoc()
docx_doc = DOCXDoc()
text_doc = TEXTDoc()

pdf_doc.process()
docx_doc.process()
text_doc.process()