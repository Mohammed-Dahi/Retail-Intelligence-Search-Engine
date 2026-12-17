# Document Search Engine

## Overview

This module implements a document search engine that allows users to upload documents and search their contents through an interactive Streamlit web application.

The search engine uses two information retrieval techniques:

- TF-IDF with cosine similarity.
- BM25 ranking.

Users can select the ranking method and specify how many search results they want to retrieve.

## Features

- Upload multiple documents dynamically.
- Extract text from PDF, DOCX, and TXT files.
- Search document contents using natural-language queries.
- Choose between TF-IDF and BM25 ranking.
- Configure the number of returned results.
- Preview relevant document content.
- Track the number of indexed documents.
- Clear indexed documents through the interface.
- Replace previously indexed documents when uploading an updated file with the same filename.

## Project Structure

```text
05_Search_Engine/
├── app.py
├── document_processor.py
├── indexer.py
├── search.py
└── README.md
```

### Main Components

| File | Responsibility |
|---|---|
| `app.py` | Streamlit user interface and application workflow. |
| `document_processor.py` | Extracts text from supported document formats. |
| `indexer.py` | Implements text tokenization, TF-IDF, and BM25 indexing. |
| `search.py` | Connects document processing, indexing, and search operations. |

## Search Methods

### 1. TF-IDF

TF-IDF (Term Frequency–Inverse Document Frequency) represents documents and queries using term importance.

The system uses cosine similarity to rank documents according to their similarity to the search query.

### 2. BM25

BM25 is a probabilistic ranking function used in information retrieval.

It evaluates document relevance using term frequency, inverse document frequency, and document length normalization.

## Installation

Install the project dependencies:

```bash
pip install -r requirements.txt
```

The requirements file is located in the project root directory.

## Running the Application

Navigate to the Search Engine directory:

```bash
cd 05_Search_Engine
```

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your web browser.

## How to Use

1. Open the Streamlit application.
2. Upload one or more PDF, DOCX, or TXT documents.
3. Select the search method (TF-IDF or BM25).
4. Enter a search query.
5. Choose the number of results to display.
6. Review the ranked results and document previews.

## Testing

The application was tested locally using TXT documents.

Test scenarios included:

- Uploading multiple documents.
- Searching for Python programming concepts.
- Searching for SQL and relational database concepts.
- Uploading an additional machine learning document dynamically.
- Searching for Random Forest and machine learning concepts.
- Switching between TF-IDF and BM25.

The tested upload and search workflows operated successfully.

PDF and DOCX extraction are implemented but were not separately verified during testing.

## Current Implementation Limitations

- The search index is stored in application memory and is not persistent after restarting the application.
- The tokenizer and stop-word configuration are primarily English-oriented.
- Arabic and other multilingual search capabilities are not implemented.
- The application is designed as a demonstration system rather than a production-scale search platform.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Rank-BM25
- PyPDF
- python-docx
