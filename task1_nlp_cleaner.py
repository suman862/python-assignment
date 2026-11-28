
import re
from nltk import pos_tag
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer
import json
from collections import Counter
import os


def clean_tickets(tickets):
    """Remove duplicate and invalid tickets, then clean query text."""

    cleaned_tickets = []
    seen_ticket_ids = set()

    for ticket in tickets:

        # Step 1: Validate ticket structure
        if not isinstance(ticket, dict):
            continue

        # Step 2: Validate ticket ID and query
        ticket_id = ticket.get("ticket_id")
        query = ticket.get("query")

        if not isinstance(ticket_id, str) or not ticket_id.strip():
            continue

        if not isinstance(query, str) or not query.strip():
            continue

        # Step 3: Remove duplicate ticket IDs
        if ticket_id in seen_ticket_ids:
            continue

        seen_ticket_ids.add(ticket_id)

        # Step 4: Remove leading and trailing whitespace
        query = query.strip()

        # Step 5: Remove HTML tags while preserving word separation
        query = re.sub(r"<[^>]*>", " ", query)
        query = re.sub(r"\s+", " ", query).strip()

        # Step 6: Reject queries that become empty after cleaning
        if not query:
            continue

        # Step 7: Preserve the original ticket
        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets


STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my",
    "to", "from", "or", "can", "how", "what", "after",
    "a", "an", "are", "in", "of", "for", "with"
}


def preprocess_text(text):
    """Normalize text, tokenize it, and remove common English stop words."""

    # Step 1: Handle invalid input
    if not isinstance(text, str) or not text.strip():
        return []

    # Step 2: Convert text to lowercase
    text = text.lower()

    # Step 3: Remove punctuation and special characters without merging words
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    # Step 4: Tokenize text into individual words
    tokens = text.split()

    # Step 5: Remove common English stop words
    tokens = [word for word in tokens if word not in STOP_WORDS]

    # Step 6: Apply lemmatization
    tokens = lemmatize_tokens(tokens)

    # Step 7: Return processed tokens
    return tokens


def lemmatize_tokens(tokens):
    """Convert tokens into their dictionary base forms."""

    lemmatizer = WordNetLemmatizer()
    tagged_tokens = pos_tag(tokens)

    lemmatized_tokens = []

    for word, tag in tagged_tokens:
        if tag in {"JJR", "JJS"}:
            lemmatized_tokens.append(word)
            continue
        elif tag.startswith("J"):
            pos = wordnet.ADJ
        elif tag.startswith("V"):
            pos = wordnet.VERB
        elif tag.startswith("N"):
            pos = wordnet.NOUN
        elif tag.startswith("R"):
            pos = wordnet.ADV
        else:
            pos = wordnet.NOUN

        lemma = lemmatizer.lemmatize(word, pos=pos)
        lemmatized_tokens.append(lemma)

    return lemmatized_tokens


def analyze_tickets(cleaned_tickets):
    """Analyze ticket categories and keywords, then save processed tickets."""

    category_counts = Counter()
    keyword_counts = Counter()
    processed_tickets = []

    # Step 1: Process each cleaned ticket
    for ticket in cleaned_tickets:

        # Step 2: Count tickets by category
        category_counts[ticket["category"]] += 1

        # Step 3: Preprocess the original cleaned query
        tokens = preprocess_text(ticket["query"])

        # Step 4: Count keyword frequencies
        keyword_counts.update(tokens)

        # Step 5: Preserve the original ticket and add tokens
        processed_ticket = ticket.copy()
        processed_ticket["tokens"] = tokens

        processed_tickets.append(processed_ticket)

    # Step 6: Get the five most frequent keywords
    top_keywords = keyword_counts.most_common(5)

    # Step 7: Create output directory if it does not exist
    os.makedirs("data", exist_ok=True)

    # Step 8: Save processed tickets as JSON
    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as file:
        json.dump(processed_tickets, file, indent=4, ensure_ascii=False)

    # Step 9: Return analysis results
    return {
        "category_counts": dict(category_counts),
        "top_keywords": top_keywords
    }


# Application entry point
def main():
    """Load, clean, analyze, and save support tickets."""

    # Step 1: Load the original support tickets
    input_file = "data/support_tickets.json"

    with open(input_file, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    print(f"Original tickets: {len(tickets)}")

    # Step 2: Clean the tickets
    cleaned_tickets = clean_tickets(tickets)

    print(f"Cleaned tickets: {len(cleaned_tickets)}")

    # Step 3: Analyze the cleaned tickets
    results = analyze_tickets(cleaned_tickets)

    # Step 4: Display category counts
    print("\nTicket counts by category:")

    for category, count in results["category_counts"].items():
        print(f"{category}: {count}")

    # Step 5: Display the five most frequent keywords
    print("\nTop five keywords:")

    for keyword, count in results["top_keywords"]:
        print(f"{keyword}: {count}")

    print("\nProcessed tickets saved to data/cleaned_tickets.json")


# Script execution guard
if __name__ == "__main__":
    main()
