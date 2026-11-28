import requests
from unittest.mock import patch

from task2_api_client import get_documents


def test_timeout_returns_mock_documents():

    with patch(
        "task2_api_client.requests.get",
        side_effect=requests.exceptions.Timeout
    ):

        documents = get_documents()

    assert len(documents) == 2
    assert documents[0]["doc_id"] == 101
    assert documents[1]["doc_id"] == 102

    print("Timeout test passed!")


if __name__ == "__main__":
 test_timeout_returns_mock_documents()