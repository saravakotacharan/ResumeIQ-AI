
"""
ResumeIQ - Resume Parser
========================

Purpose:
    Extract readable text from PDF resumes.

Features:
    1. Extract text from uploaded PDF resumes.
    2. Support Streamlit UploadedFile objects and PDF bytes.
    3. Extract text page by page.
    4. Preserve useful line breaks.
    5. Handle empty, invalid, corrupted and password-protected PDFs.
    6. Detect scanned PDFs that contain no extractable text.

Technology:
    PyMuPDF (fitz)
"""

from typing import Any

import fitz


class ResumeParsingError(Exception):
    """
    Custom exception raised when a resume cannot be parsed.
    """
    pass


def _get_pdf_bytes(uploaded_file: Any) -> bytes:
    """
    Convert an uploaded PDF or byte-like object into PDF bytes.

    Supported inputs:
        - bytes
        - bytearray
        - Streamlit UploadedFile
        - File-like objects with read()

    Returns:
        bytes: PDF file content.

    Raises:
        ResumeParsingError: If the input cannot be read.
    """

    if isinstance(uploaded_file, bytes):
        pdf_bytes = uploaded_file

    elif isinstance(uploaded_file, bytearray):
        pdf_bytes = bytes(uploaded_file)

    elif hasattr(uploaded_file, "getvalue"):
        pdf_bytes = uploaded_file.getvalue()

    elif hasattr(uploaded_file, "read"):
        try:
            current_position = None

            if hasattr(uploaded_file, "tell"):
                current_position = uploaded_file.tell()

            if hasattr(uploaded_file, "seek"):
                uploaded_file.seek(0)

            pdf_bytes = uploaded_file.read()

            if current_position is not None and hasattr(
                uploaded_file, "seek"
            ):
                uploaded_file.seek(current_position)

        except Exception as error:
            raise ResumeParsingError(
                f"Unable to read the uploaded PDF: {error}"
            ) from error

    else:
        raise ResumeParsingError(
            "Invalid input. Please provide a PDF file or PDF bytes."
        )

    if not isinstance(pdf_bytes, (bytes, bytearray)):
        raise ResumeParsingError(
            "The uploaded file did not return valid PDF data."
        )

    pdf_bytes = bytes(pdf_bytes)

    if not pdf_bytes:
        raise ResumeParsingError(
            "The uploaded PDF is empty."
        )

    return pdf_bytes


def extract_text_from_pdf(uploaded_file: Any) -> str:
    """
    Extract readable text from a PDF resume.

    Args:
        uploaded_file:
            Streamlit UploadedFile object or PDF bytes.

    Returns:
        str: Extracted and cleaned resume text.

    Raises:
        ResumeParsingError:
            If the PDF is invalid, empty, password-protected,
            corrupted or contains no extractable text.
    """

    pdf_bytes = _get_pdf_bytes(uploaded_file)

    try:
        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

    except Exception as error:
        raise ResumeParsingError(
            "Unable to open the PDF. Please upload a valid PDF resume."
        ) from error

    extracted_pages = []

    try:
        if document.needs_pass:
            raise ResumeParsingError(
                "This PDF is password-protected. "
                "Please upload an unlocked PDF resume."
            )

        if document.page_count == 0:
            raise ResumeParsingError(
                "The uploaded PDF does not contain any pages."
            )

        for page_number, page in enumerate(document, start=1):

            try:
                page_text = page.get_text(
                    "text",
                    sort=True
                )

            except Exception as error:
                raise ResumeParsingError(
                    f"Unable to extract text from PDF page "
                    f"{page_number}: {error}"
                ) from error

            if page_text:
                page_text = page_text.replace("\x00", "")
                page_text = page_text.replace("\r\n", "\n")
                page_text = page_text.replace("\r", "\n")
                page_text = page_text.strip()

            if page_text:
                extracted_pages.append(page_text)

    finally:
        document.close()

    if not extracted_pages:
        raise ResumeParsingError(
            "No readable text was found in this PDF. "
            "The resume may be scanned or image-based. "
            "OCR support is not included in this parser."
        )

    resume_text = "\n\n".join(extracted_pages)

    resume_text = resume_text.strip()

    if not resume_text:
        raise ResumeParsingError(
            "Text extraction completed, but no usable resume text "
            "was found."
        )

    return resume_text


def get_pdf_page_count(uploaded_file: Any) -> int:
    """
    Return the number of pages in an uploaded PDF.

    Args:
        uploaded_file:
            Streamlit UploadedFile object or PDF bytes.

    Returns:
        int: Total number of PDF pages.
    """

    pdf_bytes = _get_pdf_bytes(uploaded_file)

    try:
        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        try:
            if document.needs_pass:
                raise ResumeParsingError(
                    "This PDF is password-protected."
                )

            return document.page_count

        finally:
            document.close()

    except ResumeParsingError:
        raise

    except Exception as error:
        raise ResumeParsingError(
            "Unable to read the PDF page count."
        ) from error
