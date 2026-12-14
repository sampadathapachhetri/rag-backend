
import pytest
import anyio

from io import BytesIO
from fastapi import UploadFile, HTTPException

from app.services.ingestion import extract_text


def test_txt_extraction():
    content = b"Hello, this is a test document."

    file = UploadFile(
        filename="test.txt",
        file=BytesIO(content),
    )

    result = anyio.run(extract_text, file)

    assert result == "Hello, this is a test document."


def test_unsupported_file():
    file = UploadFile(
        filename="test.docx",
        file=BytesIO(b"Some content"),
    )

    with pytest.raises(HTTPException) as error:
        anyio.run(extract_text, file)

    assert error.value.status_code == 400


def test_empty_txt():
    file = UploadFile(
        filename="empty.txt",
        file=BytesIO(b""),
    )

    with pytest.raises(HTTPException) as error:
        anyio.run(extract_text, file)

    assert error.value.status_code == 400
