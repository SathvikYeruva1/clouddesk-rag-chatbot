"""
Reads every .md file in ../data, splits it into chunks, embeds each chunk,
and uploads everything to an Azure AI Search vector index.

Run this once before starting the chatbot, and again any time you change
the files in the data/ folder.
"""

import os
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SimpleField,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    VectorSearch,
    HnswAlgorithmConfiguration,
    VectorSearchProfile,
)

from rag import embed, SEARCH_ENDPOINT, SEARCH_KEY, SEARCH_INDEX

DATA_FOLDER = os.path.join(os.path.dirname(__file__), "..", "data")

index_client = SearchIndexClient(
    endpoint=SEARCH_ENDPOINT, credential=AzureKeyCredential(SEARCH_KEY)
)


def create_index():
    fields = [
        SimpleField(name="id", type=SearchFieldDataType.String, key=True),
        SearchableField(name="content", type=SearchFieldDataType.String),
        SimpleField(name="source", type=SearchFieldDataType.String, filterable=True),
        SearchField(
            name="content_vector",
            type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
            searchable=True,
            vector_search_dimensions=1536,
            vector_search_profile_name="default-profile",
        ),
    ]
    vector_search = VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="hnsw-config")],
        profiles=[
            VectorSearchProfile(
                name="default-profile", algorithm_configuration_name="hnsw-config"
            )
        ],
    )
    index = SearchIndex(name=SEARCH_INDEX, fields=fields, vector_search=vector_search)
    index_client.create_or_update_index(index)
    print(f"Index '{SEARCH_INDEX}' is ready.")


def chunk_text(text, chunk_size=250, overlap=40):
    """Simple word-based chunking with overlap."""
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = end - overlap
    return chunks


def main():
    create_index()

    search_client = SearchClient(
        endpoint=SEARCH_ENDPOINT,
        index_name=SEARCH_INDEX,
        credential=AzureKeyCredential(SEARCH_KEY),
    )

    documents = []
    doc_id = 0

    files = [f for f in os.listdir(DATA_FOLDER) if f.lower().endswith(".md")]
    if not files:
        print(f"No .md files found in {DATA_FOLDER}. Add some and re-run.")
        return

    for filename in files:
        path = os.path.join(DATA_FOLDER, filename)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()

        for chunk in chunk_text(text):
            if not chunk.strip():
                continue
            vector = embed(chunk)
            documents.append(
                {
                    "id": str(doc_id),
                    "content": chunk,
                    "source": filename,
                    "content_vector": vector,
                }
            )
            doc_id += 1
        print(f"Processed {filename}")

    search_client.upload_documents(documents=documents)
    print(f"\nUploaded {len(documents)} chunks from {len(files)} files to '{SEARCH_INDEX}'.")


if __name__ == "__main__":
    main()
