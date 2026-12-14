
from io import BytesIO

from fastapi import UploadFile, HTTPException
from pypdf import PdfReader


async def extract_text(file: UploadFile) -> str:
    """Extract text from an uploaded PDF or TXT file."""

    filename = (file.filename or "").lower()

    if filename.endswith(".txt"):
        content = await file.read()

        text = content.decode("utf-8-sig")

    elif filename.endswith(".pdf"):
        content = await file.read()

        pdf = PdfReader(BytesIO(content))

        extracted_pages = []

        for page in pdf.pages:
            page_text = page.extract_text() or ""
            extracted_pages.append(page_text)

        text = "\n".join(extracted_pages)

    else:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported.",
        )

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="The uploaded file contains no extractable text.",
        )

    return text
