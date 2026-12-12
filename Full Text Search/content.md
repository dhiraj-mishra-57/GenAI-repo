# Bird Search — Pinecone Full-Text Search

This notebook demonstrates [Pinecone Full-Text Search](https://docs.pinecone.io/guides/search/full-text-search) using a corpus of North American bird Wikipedia articles — one document per bird.

**Index fields:**

| Field | Type | Query type | Configuration |
|---|---|---|---|
| `bird_name` | string | full text | ✅ `{language: "en"}` |
| `intro` | string | full text | ✅ `{language: "en"}` |
| `body` | string | full text | ✅ `{language: "en", stemming: True}` |
| `image_embedding` | dense vector | semantic | dim 768, cosine |

## Prerequisites

- **Pinecone account and API key** — [sign up](https://app.pinecone.io/) and create an API key in the console.
- **Google Cloud project with Gemini API access** — enable the Gemini API and create an API key in [Google AI Studio](https://aistudio.google.com/apikey). Required for section 2 (image embedding) and section 16 (vector search). This notebook uses `gemini-embedding-2` embedding model for multi-modal embedding.