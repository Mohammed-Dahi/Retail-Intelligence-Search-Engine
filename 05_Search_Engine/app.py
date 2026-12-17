"""
Retail Intelligence - Document Search Engine
---------------------------------------------
Streamlit interface for uploading and searching documents.
"""

import streamlit as st
import hashlib

from search import DocumentSearchEngine


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Document Search Engine",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Dynamic Document Search Engine")

st.write(
    "Upload your documents, index them automatically, "
    "and search their contents using TF-IDF or BM25."
)


# ==========================================
# INITIALIZE SESSION STATE
# ==========================================

if "search_engine" not in st.session_state:
    st.session_state.search_engine = DocumentSearchEngine()

if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()


engine = st.session_state.search_engine


# ==========================================
# DOCUMENT UPLOAD SECTION
# ==========================================

st.header("1. Upload Documents")

uploaded_files = st.file_uploader(
    "Choose PDF, DOCX, or TXT files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)


if uploaded_files:

    for uploaded_file in uploaded_files:

        file_bytes = uploaded_file.getvalue()

        file_signature = hashlib.md5(
            uploaded_file.name.encode() + file_bytes
        ).hexdigest()

        if file_signature not in st.session_state.processed_files:

            try:

                result = engine.add_document(uploaded_file)

                st.session_state.processed_files.add(
                    file_signature
                )

                st.success(
                    f"Indexed: {result['filename']} "
                    f"({result['characters']} characters)"
                )

            except Exception as error:

                st.error(
                    f"Could not process {uploaded_file.name}: {error}"
                )


# ==========================================
# DOCUMENT STATISTICS
# ==========================================

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Indexed Documents",
        engine.get_document_count()
    )

with col2:
    st.metric(
        "Search Algorithms",
        "2"
    )


# ==========================================
# SEARCH SECTION
# ==========================================

st.header("2. Search Documents")

query = st.text_input(
    "Enter your search query",
    placeholder="Example: Python programming"
)

col1, col2 = st.columns(2)

with col1:

    search_method = st.selectbox(
        "Ranking Algorithm",
        ["BM25", "TF-IDF"]
    )

with col2:

    top_k = st.slider(
        "Number of Results",
        min_value=1,
        max_value=10,
        value=5
    )


if st.button("Search", type="primary"):

    if not query.strip():

        st.warning("Please enter a search query.")

    elif engine.get_document_count() == 0:

        st.warning("Please upload documents before searching.")

    else:

        results = engine.search(
            query=query,
            method=search_method,
            top_k=top_k
        )

        st.subheader("Search Results")

        if not results:

            st.info("No relevant documents found.")

        else:

            st.success(
                f"Found {len(results)} relevant documents."
            )

            for rank, result in enumerate(results, start=1):

                with st.expander(
                    f"{rank}. {result['filename']} "
                    f"— Score: {result['score']:.4f}"
                ):

                    st.write("**Document Preview:**")

                    st.write(result["text"][:1500])

                    st.caption(
                        f"Ranking Method: {search_method}"
                    )


# ==========================================
# RESET SECTION
# ==========================================

st.divider()

if st.button("Clear All Documents"):

    st.session_state.search_engine = DocumentSearchEngine()

    st.session_state.processed_files = set()

    st.rerun()


st.caption(
    "Retail Intelligence & Document Search Engine | "
    "Powered by Python, Streamlit, TF-IDF, and BM25"
)
