# CloudDesk Support Assistant

A Retrieval-Augmented Generation (RAG) chatbot built on **Azure OpenAI** and **Azure AI Search**, with a lightweight web chat interface. This is a trial/demo project exploring Azure's AI stack — the "product" it supports (CloudDesk) is fictional, and its documentation was generated for demonstration purposes.

## What it does

The assistant answers natural-language questions using only a private set of documents (a mock product knowledge base), rather than relying on general model knowledge. This is the same pattern used for real internal tools like support bots, HR assistants, and internal documentation search.

Example questions it can answer:
- "How much does the Pro plan cost?"
- "What happens if I delete a card by accident?"
- "Does the free plan include automations?"
- "How do I authenticate with the API?"

## How it works

```
User question
     │
     ▼
Question is embedded into a vector (Azure OpenAI)
     │
     ▼
Azure AI Search finds the most relevant chunks of the knowledge base (vector search)
     │
     ▼
Question + retrieved context sent to an Azure OpenAI chat model
     │
     ▼
Answer streams back to the chat UI in the browser
```

This is the standard RAG (Retrieval-Augmented Generation) architecture: instead of fine-tuning a model on custom data, relevant context is retrieved at query time and passed into the prompt, which keeps answers grounded in the source documents and easy to update.

## Tech stack

| Layer | Technology |
|---|---|
| LLM + Embeddings | Azure OpenAI (Azure AI Foundry) |
| Vector search / retrieval | Azure AI Search |
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript (no framework) |

## Project structure

```
clouddesk-rag-chatbot/
├── data/              # Source knowledge base (markdown docs)
├── backend/
│   ├── rag.py         # Embedding, retrieval, and answer generation
│   ├── build_index.py # Indexes the knowledge base into Azure AI Search
│   └── app.py         # Flask API + serves the chat frontend
├── frontend/           # Chat widget UI
└── requirements.txt
```

## Running it locally

```bash
# 1. Install dependencies
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Configure Azure credentials
cp .env.example .env   # then fill in your Azure OpenAI + AI Search values

# 3. Build the search index from the knowledge base
cd backend
python build_index.py

# 4. Run the chatbot
python app.py
```

Then open the app in a browser to chat with the assistant.

## Notes

This is a proof-of-concept, not a production deployment: there's no authentication on the API, conversation history is stored in memory only, and the knowledge base is intentionally small. The same architecture scales to real use cases by swapping in real documents and adding standard production concerns (auth, persistent storage, monitoring).
