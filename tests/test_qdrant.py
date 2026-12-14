
from app.integrations.qdrant_client import qdrant_service


def test_qdrant_connection():
    collections = qdrant_service.client.get_collections()

    assert collections is not None


def test_create_collection():
    qdrant_service.create_collection()

    collections = qdrant_service.client.get_collections()

    collection_names = [
        collection.name
        for collection in collections.collections
    ]

    assert qdrant_service.collection_name in collection_names
