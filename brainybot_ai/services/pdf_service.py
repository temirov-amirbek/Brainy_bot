import PyPDF2
import docx
import os

class DocumentService:
    @staticmethod
    def extract_text_from_pdf(file_path):
        text = ""
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text

    @staticmethod
    def extract_text_from_docx(file_path):
        doc = docx.Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])

    @staticmethod
    def extract_text_from_txt(file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    @classmethod
    def extract_text(cls, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".pdf":
            return cls.extract_text_from_pdf(file_path)
        elif ext == ".docx":
            return cls.extract_text_from_docx(file_path)
        elif ext == ".txt":
            return cls.extract_text_from_txt(file_path)
        return None

document_service = DocumentService()
