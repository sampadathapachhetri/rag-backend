
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.document import Document
from app.services.ingestion import extract_text
from app.services.chunking import fixed_chunking, recursive_chunking
from app.services.embeddings import embedding_service
from app.integrations.qdrant_client import qdrant_service


router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Documents"],
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    chunking_strategy: str = Form("fixed"),
    db: Session = Depends(get_db),
):
    """Upload, process, embed and store a document."""

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required.",
        )

    if chunking_strategy not in ["fixed", "recursive"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid chunking strategy.",
        )

    # Step 1: Extract text
    text = await extract_text(file)

    # Step 2: Chunk the text
    if chunking_strategy == "fixed":
        chunks = fixed_chunking(text)
    else:
        chunks = recursive_chunking(text)

    if not chunks:
        raise HTTPException(
            status_code=400,
            detail="No chunks generated from document.",
        )

    # Step 3: Generate embeddings
    embeddings = embedding_service.generate_embeddings(chunks)

    # Step 4: Save document metadata
    document = Document(
        filename=file.filename,
        file_type=file.filename.rsplit(".", 1)[-1].lower(),
        chunk_count=len(chunks),
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    # Step 5: Store vectors in Qdrant
    try:
        qdrant_service.create_collection()

        qdrant_service.store_chunks(
            chunks=chunks,
            embeddings=embeddings,
            document_id=document.id,
            filename=document.filename,
        )

    except Exception as error:
        db.delete(document)
        db.commit()

        raise HTTPException(
            status_code=500,
            detail="Failed to store document vectors.",
        ) from error

    return {
        "message": "Document uploaded successfully.",
        "document_id": document.id,
        "filename": document.filename,
        "chunking_strategy": chunking_strategy,
        "chunks_created": len(chunks),
    }
