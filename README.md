# Vertex AI RAG Agent

A Retrieval Augmented Generation agent built with Google Agent Development Kit (ADK) and Vertex AI. Allows querying, managing, and organizing document corpora through natural language.

## What It Does

- Query document corpora with natural language
- Create, list, and manage document corpora
- Add documents from Google Drive or GCS
- Get corpus details and delete resources when needed

## Requirements

- Google Cloud project with Vertex AI API enabled
- Python 3.9+
- Google Cloud credentials configured

## Quick Start

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export GOOGLE_CLOUD_PROJECT="your-project-id"
export GOOGLE_CLOUD_LOCATION="us-central1"

# Run the agent
python -m rag_agent
```

## Available Tools

| Tool | Description |
|------|-------------|
| `rag_query` | Query a corpus with a question |
| `list_corpora` | List all available corpora |
| `create_corpus` | Create a new corpus |
| `add_data` | Add documents from Drive/GCS |
| `get_corpus_info` | Get details about a corpus |
| `delete_document` | Remove a document |
| `delete_corpus` | Delete an entire corpus |

## Environment Variables

- `GOOGLE_CLOUD_PROJECT` - Your GCP project ID
- `GOOGLE_CLOUD_LOCATION` - GCP region (e.g., `us-central1`)

## Common Issues

- **Auth errors**: Run `gcloud auth application-default login`
- **API not enabled**: `gcloud services enable aiplatform.googleapis.com`
- **Missing vars**: Check that both `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` are set
