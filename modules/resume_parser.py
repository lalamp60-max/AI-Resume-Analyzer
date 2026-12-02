
import io
from pathlib import Path

from pypdf import PdfReader
import docx2txt


def extract_pdf_text(file_bytes):
    """
    Extract text from an uploaded PDF resume.
    """

    try:
        pdf_file = io.BytesIO(file_bytes)
        pdf_reader = PdfReader(pdf_file)

        if pdf_reader.is_encrypted:
            try:
                pdf_reader.decrypt("")
            except Exception:
                raise ValueError(
                    "This PDF is password protected. "
                    "Please upload an unlocked PDF."
                )

        extracted_text = []

        for page_number, page in enumerate(pdf_reader.pages, start=1):

            page_text = page.extract_text()

            if page_text:
                extracted_text.append(page_text)

        final_text = "\n".join(extracted_text)

        if not final_text.strip():
            raise ValueError(
                "No readable text found in this PDF. "
                "Please upload a text-based PDF resume."
            )

        return final_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Unable to read PDF file: {str(error)}"
        )


def extract_docx_text(file_bytes):
    """
    Extract text from an uploaded DOCX resume
    using docx2txt without requiring python-docx/lxml.
    """

    try:
        docx_file = io.BytesIO(file_bytes)

        extracted_text = docx2txt.process(docx_file)

        if not extracted_text or not extracted_text.strip():
            raise ValueError(
                "No readable text found in this DOCX file."
            )

        return extracted_text.strip()

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Unable to read DOCX file: {str(error)}"
        )


def extract_resume_text(uploaded_file):
    """
    Main function to extract text from PDF or DOCX resumes.

    Parameters:
        uploaded_file: Streamlit uploaded file object.

    Returns:
        Extracted resume text as a string.
    """

    if uploaded_file is None:
        raise ValueError("Please upload a resume first.")

    file_name = uploaded_file.name
    file_extension = Path(file_name).suffix.lower()

    if file_extension not in [".pdf", ".docx"]:
        raise ValueError(
            "Unsupported file format. "
            "Please upload a PDF or DOCX resume."
        )

    try:
        file_bytes = uploaded_file.getvalue()

        if not file_bytes:
            raise ValueError("The uploaded file is empty.")

        if file_extension == ".pdf":

            resume_text = extract_pdf_text(file_bytes)

        elif file_extension == ".docx":

            resume_text = extract_docx_text(file_bytes)

        if len(resume_text.strip()) < 20:
            raise ValueError(
                "Resume contains very little readable text. "
                "Please upload a complete resume."
            )

        return resume_text.strip()

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Resume processing failed: {str(error)}"
        )
