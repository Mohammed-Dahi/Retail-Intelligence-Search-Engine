"""
Document Search Engine
----------------------
Connects document processing with search indexing.
"""

from document_processor import extract_text
from indexer import SearchIndexer


class DocumentSearchEngine:

    def __init__(self):

        self.documents = []
        self.indexer = SearchIndexer()

    def add_document(self, uploaded_file):
        """
        Extract and index an uploaded document.

        New uploads are indexed immediately.
        """

        filename = uploaded_file.name

        # Extract document text
        text = extract_text(uploaded_file, filename)

        # Avoid duplicate filenames
        self.documents = [
            doc for doc in self.documents
            if doc["filename"] != filename
        ]

        # Add the new document
        self.documents.append({
            "filename": filename,
            "text": text
        })

        # Rebuild search indexes
        self.indexer.build_index(self.documents)

        return {
            "filename": filename,
            "characters": len(text),
            "total_documents": len(self.documents)
        }

    def search(self, query, method="BM25", top_k=5):
        """
        Search indexed documents.

        Supported methods:
        - BM25
        - TF-IDF
        """

        if method.upper() == "BM25":

            return self.indexer.search_bm25(
                query,
                top_k
            )

        elif method.upper() == "TF-IDF":

            return self.indexer.search_tfidf(
                query,
                top_k
            )

        else:

            raise ValueError(
                "Unsupported search method. "
                "Choose BM25 or TF-IDF."
            )

    def get_document_count(self):
        """Return the number of indexed documents."""

        return len(self.documents)
