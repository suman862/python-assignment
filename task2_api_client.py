import requests
import logging
from typing import List, Dict, Any

API_URL = "https://jsonplaceholder.typicode.com/posts"

# Configure logging with timestamps and severity levels
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s"
)


def fetch_posts() -> List[Dict[str, Any]]:
    """Fetch the first five posts from JSONPlaceholder."""
    logging.info("Starting API request: %s", API_URL)

    response = requests.get(API_URL, timeout=10)
    
    # Check for HTTP errors BEFORE attempting to parse JSON
    response.raise_for_status()

    posts = response.json()

    if not isinstance(posts, list):
        raise ValueError("Expected API response to be a list.")

    logging.info("API request successful. Received %d posts.", len(posts))
    return posts[:5]


def transform_posts(posts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Transform raw API posts into clean document records."""
    documents = []

    for post in posts:
        if not isinstance(post, dict):
            raise ValueError("Each post must be a dictionary.")
        if not isinstance(post.get("title"), str):
            raise ValueError("Post title must be a string.")
        if not isinstance(post.get("body"), str):
            raise ValueError("Post body must be a string.")
        if "id" not in post:
            raise ValueError("Post ID is missing.")

        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        }

        documents.append(document)

    return documents


def get_mock_documents() -> List[Dict[str, Any]]:
    """Return two mock documents as a fallback. Kept as a pure function."""
    return [
        {
            "doc_id": 101,
            "title": "Mock document one",
            "content": "This is sample content for the first document.",
            "word_count": 8
        },
        {
            "doc_id": 102,
            "title": "Mock document two",
            "content": "This is sample content for the second document.",
            "word_count": 8
        }
    ]


def get_documents() -> List[Dict[str, Any]]:
    """Fetch and transform posts, or return fallback documents on failure."""
    try:
        posts = fetch_posts()
        documents = transform_posts(posts)
        logging.info("Successfully transformed %d documents.", len(documents))
        return documents

    except requests.exceptions.Timeout:
        logging.error("API request timed out.")
    except requests.exceptions.ConnectionError:
        logging.error("Could not establish a connection to the API.")
    except requests.exceptions.HTTPError as error:
        logging.error("HTTP error occurred: %s", error)
    except requests.exceptions.RequestException as error:
        logging.error("API request failed: %s", error)
    except (ValueError, KeyError, TypeError) as error:
        logging.error("Unexpected API response or transformation error: %s", error)

    # Log the fallback activation here, maintaining separation of concerns
    logging.warning("API failed. Returning two mock documents as fallback.")
    return get_mock_documents()


if __name__ == "__main__":
    documents = get_documents()
    print(f"Retrieved {len(documents)} documents")
    for document in documents:
        print(document)