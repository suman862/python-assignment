
# Python Data Processing & API Integration

A Python project for processing structured support-ticket data, performing basic natural language preprocessing, and retrieving data from external APIs with robust error handling.

## Project Structure

```text
python-assignment/
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
├── assignmentenv/
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── test_task2_api_client.py
├── ANSWERS.md
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11 or later
- Conda 

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/suman862/python-assignment.git
   cd python-assignment
   ```

2. Create a Conda environment:

   ```bash
   conda create -p assignmentenv python=3.11 -y
   ```

3. Activate the environment:

   ```bash
   conda activate ./assignmentenv
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Download the required NLTK language resources:

   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger'); nltk.download('wordnet'); nltk.download('omw-1.4')"
   ```

## Features

### Part 1: Data Cleaning and Text Processing

Processes support-ticket records by:

- Removing duplicate records using ticket IDs.
- Filtering missing and empty queries.
- Removing HTML tags and normalizing text.
- Converting text to lowercase and removing punctuation.
- Tokenizing text and filtering common English stop words.
- Applying POS-aware lemmatization via NLTK.
- Calculating category statistics and frequent keywords.

Run:

```bash
python task1_nlp_cleaner.py
```

The processed records are saved to `data/cleaned_tickets.json`.

### Part 2: API Integration

Retrieves sample posts from the JSONPlaceholder API.

The client includes:

- HTTP request timeouts.
- Response status validation via `raise_for_status()`.
- Exception handling for request failures.
- Structured logging with timestamps.
- Fallback data for unavailable services.

Run:

```bash
python task2_api_client.py
```

### Part 3: AI / RAG & Safety Concepts

Written responses covering prompt engineering, hallucinations, RAG architecture, and AI safety guardrails are provided in `ANSWERS.md`.

## Testing

Run the API client tests:

```bash
python test_task2_api_client.py
```

## Assumptions

1. **NLTK over spaCy** — Chose NLTK for lemmatization as it is lighter-weight and sufficient for the assignment scope; spaCy would add a heavy dependency for minimal benefit.
2. **Regex for HTML stripping** — Used `re.sub(r"<[^>]*>", " ", text)` instead of BeautifulSoup because the input HTML is simple and predictable.
3. **Punctuation replaced with spaces** (not removed) during tokenization to prevent accidental word merging (e.g., `"Wi-Fi"` → `["wi", "fi"]`, not `"wifi"`).
4. **First-occurrence deduplication** — When duplicate `ticket_id`s appear, the first record is preserved per the assignment specification.
5. **API timeout of 10 seconds** — Chosen as a reasonable balance between responsiveness and tolerance for slow networks.
6. **Mock fallback documents** use `doc_id` values of 101 and 102 to avoid collision with real JSONPlaceholder IDs (which start at 1).

## Challenges Encountered

1. **NLTK data dependencies** — The lemmatizer and POS tagger require downloaded corpora that are not installed by `pip install nltk`. Resolved by adding explicit download instructions in the setup steps.
2. **Handling `null` JSON values** — The input dataset contains `"query": null`, which raises `AttributeError` if `.strip()` is called directly. Resolved by validating `isinstance(query, str)` before any string operation.
3. **HTML tags inside queries** — Tags like `<br>` appear mid-sentence. Replacing them with a space (rather than an empty string) preserves word boundaries correctly.
4. **Graceful API fallback** — The fallback documents must have the *exact same schema* as the transformed API documents so downstream code does not require special-case handling.
5. **POS tag mapping for lemmatization** — NLTK's POS tags (e.g., `JJ`, `VBZ`) do not directly match WordNet's expected tags (`ADJ`, `VERB`). Implemented a mapping function to convert between the two tagsets.

## Implementation Notes

- The first occurrence of a ticket ID is retained when duplicates are found.
- Invalid query records are excluded before text preprocessing.
- Punctuation and HTML tags are handled while preserving word boundaries.
- Keyword frequencies are calculated using the filtered tokens.
- API fallback records follow a consistent response structure.

## Dependencies

Dependencies are maintained in `requirements.txt`:

- `requests` — HTTP client for API integration.
- `nltk` — Natural language processing (tokenization, lemmatization).



## Development

A Conda environment (`assignmentenv`) is used to isolate project dependencies. Generated Python cache files, local environments, and unnecessary development files are excluded through `.gitignore`.


