from unittest.mock import patch
from llm_service import generate_response


@patch("llm_service.call_external_llm")
def test_generate_response(mock_llm):

    mock_llm.return_value = "RAG combines retrieval and generation"

    result = generate_response("Explain RAG")

    assert result == "RAG combines retrieval and generation"

    mock_llm.assert_called_once_with("Explain RAG")