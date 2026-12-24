import pytest


@pytest.fixture
def sample_document():
    return {
        "document_id": 101,
        "text": "Python is powerful for AI engineering"
    }


def test_document_id(sample_document):
    assert sample_document["document_id"] == 101


def test_document_text(sample_document):
    assert "Python" in sample_document["text"]