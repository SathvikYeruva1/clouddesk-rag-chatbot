"""
Shared RAG logic: embedding, retrieval, and answer generation.
Used by both build_index.py (indexing) and app.py (serving the chatbot).
"""

import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

load_dotenv()

OPENAI_ENDPOINT = os.environ["AZURE_OPENAI_ENDPOINT"]
OPENAI_KEY = os.environ["AZURE_OPENAI_KEY"]
EMBED_DEPLOYMENT = os.environ["AZURE_OPENAI_EMBED_DEPLOYMENT"]
CHAT_DEPLOYMENT = os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"]

SEARCH_ENDPOINT = os.environ["AZURE_SEARCH_ENDPOINT"]
SEARCH_KEY = os.environ["AZURE_SEARCH_KEY"]
SEARCH_INDEX = os.environ["AZURE_SEARCH_INDEX"]

openai_client = AzureOpenAI(
    api_key=OPENAI_KEY,
    api_version="2024-10-21",
    azure_endpoint=OPENAI_ENDPOINT,
)

search_client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=SEARCH_INDEX,
    credential=AzureKeyCredential(SEARCH_KEY),
)

SYSTEM_PROMPT = """You are the CloudDesk Support Assistant, a helpful chatbot that answers \
questions about the CloudDesk project management product using only the context provided \
below. If the answer is not contained in the context, say you don't know and suggest the \
user contact support@clouddesk.example.com. Keep answers concise and friendly."""


def embed(text: str):
    """Turn text into a vector using the Azure OpenAI embedding deployment."""
    response = openai_client.embeddings.create(input=text, model=EMBED_DEPLOYMENT)
    return response.data[0].embedding


def retrieve(question: str, top_k: int = 4):
    """Vector-search the index for the chunks most relevant to the question."""
    query_vector = embed(question)
    vector_query = VectorizedQuery(
        vector=query_vector, k_nearest_neighbors=top_k, fields="content_vector"
    )
    results = search_client.search(
        search_text=None, vector_queries=[vector_query], top=top_k
    )
    return [doc["content"] for doc in results]


def ask(question: str, history=None) -> str:
    """Retrieve relevant context and generate an answer with the chat model.

    `history` is an optional list of {"role": "user"|"assistant", "content": str}
    dicts from earlier turns in the conversation, for basic multi-turn context.
    """
    chunks = retrieve(question)
    context = "\n\n---\n\n".join(chunks) if chunks else "No relevant context found."

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    if history:
        messages.extend(history)
    messages.append(
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}",
        }
    )

    response = openai_client.chat.completions.create(
        model=CHAT_DEPLOYMENT,
        messages=messages,
    )
    return response.choices[0].message.content
