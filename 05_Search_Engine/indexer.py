"""
Search Indexer
--------------
Builds searchable indexes using TF-IDF and BM25.
"""

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from rank_bm25 import BM25Okapi


class SearchIndexer:

    def __init__(self):

        self.documents = []

        self.vectorizer = None
        self.tfidf_matrix = None
        self.bm25 = None

    @staticmethod
    def tokenize(text):
        """
        Convert text into lowercase tokens.
        """

        return re.findall(r"\b\w+\b", text.lower())

    def build_index(self, documents):
        """
        Build TF-IDF and BM25 indexes.

        Parameters:
            documents: List of dictionaries containing
                       filename and text.
        """

        self.documents = documents

        if not self.documents:
            self.vectorizer = None
            self.tfidf_matrix = None
            self.bm25 = None
            return

        texts = [
            document["text"]
            for document in self.documents
        ]

        # Build TF-IDF index
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )

        self.tfidf_matrix = self.vectorizer.fit_transform(texts)

        # Build BM25 index
        tokenized_documents = [
            self.tokenize(text)
            for text in texts
        ]

        self.bm25 = BM25Okapi(tokenized_documents)

    def search_tfidf(self, query, top_k=5):
        """
        Search documents using TF-IDF and cosine similarity.
        """

        if self.vectorizer is None or not query.strip():
            return []

        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:

            if scores[index] <= 0:
                continue

            results.append({
                "filename": self.documents[index]["filename"],
                "text": self.documents[index]["text"],
                "score": float(scores[index])
            })

        return results

    def search_bm25(self, query, top_k=5):
        """
        Search documents using BM25 ranking.
        """

        if self.bm25 is None or not query.strip():
            return []

        query_tokens = self.tokenize(query)

        scores = self.bm25.get_scores(query_tokens)

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:

            if scores[index] <= 0:
                continue

            results.append({
                "filename": self.documents[index]["filename"],
                "text": self.documents[index]["text"],
                "score": float(scores[index])
            })

        return results
