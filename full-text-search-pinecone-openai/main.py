import os
from typing import List

import pinecone
from dotenv import load_dotenv
from openai import OpenAI

# Optional external module import (commented out in favor of inline data below)
from sample_bird_data import sample_birds

# Reads .env (if present) and populates os.environ before accessing env vars
load_dotenv()


# Target Pinecone index name
INDEX_NAME = "bird-search-fts"
# Logical partition/namespace inside the index to isolate these records
NAMESPACE = "birds"
# OpenAI embedding model used to convert text into vectors
EMBEDDING_MODEL = "text-embedding-3-small"
# Vector dimension size output by text-embedding-3-small
EMBEDDING_DIM = 1536

# Fetches Pinecone API key from environment (raises KeyError if missing)
pc = os.environ["PINECONE_API_KEY"]
# Fetches OpenAI API key from environment (raises KeyError if missing)
openai_key = os.environ["OPENAI_API_KEY"]

# Initializes the OpenAI client with your API key
openai_client = OpenAI(api_key=openai_key)
# Initializes the Pinecone client with your API key
pinecone_client = pinecone.Pinecone(api_key=pc)


# Helper function that takes a list of strings and returns a list of embedding vectors
def embed_texts(texts: List[str]):
    # Sends batch embedding request to OpenAI
    response = openai_client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
    # Extracts the float vector list for each input string in order
    return [item.embedding for item in response.data]


# Checks whether the index already exists before creating it
if not pinecone_client.indexes.exists(INDEX_NAME):
    # Starts building a document schema with full-text search and dense vector fields
    schema = (
        pinecone.SchemaBuilder()
        # Enables English tokenization + stemming on bird_name
        .add_string_field("bird_name", full_text_search={"language": "en", "stemming": True})
        # Enables English tokenization + stemming on body
        .add_string_field("body", full_text_search={"language": "en", "stemming": True})
        # Defines a 1536-dim dense vector field using cosine similarity
        .add_dense_vector_field("embedding", dimension=EMBEDDING_DIM, metric="cosine")
        # Finalizes and returns the schema object
        .build()
    )

    # Creates the managed index in Pinecone
    pinecone_client.indexes.create(
        # Sets the index name
        name=INDEX_NAME,
        # Attaches the full-text + dense vector schema
        schema=schema,
        # Specifies serverless/managed AWS region
        deployment={"deployment_type": "managed", "cloud": "aws", "region": "us-east-1"},
    )

# Gets a client handle bound to the target index
index = pinecone_client.index(INDEX_NAME)


# Embeds combined name + body text for every bird
vectors = embed_texts([f"{d['bird_name']}: {d['body']}" for d in sample_birds])
# Merges each bird dict with its generated "embedding" vector
docs_to_upsert = [
    # strict=True ensures equal lengths
    {**doc, "embedding": vec} for doc, vec in zip(sample_birds, vectors, strict=True)
]
# Commented out: un-comment to actually write/update docs in Pinecone
# index.documents.upsert(namespace=NAMESPACE, documents=docs_to_upsert)


# 3. Display helper
# Formats and prints search matches for readability
def show_results(label: str, res) -> None:
    # Prints a section header for the query
    print(f"\n=== {label} ===")
    # Iterates over returned search match objects
    for m in res.matches:
        # Prints document ID, relevance score, bird name, and body text
        print(
            f"  [{m.id}] score={m.score:.4f} | "
            f"bird_name={m.get('bird_name')} | body={m.get('body')}"
        )


# Wrapper to execute searches and display results
def run_search(label: str, score_by: list, flt: dict | None = None, top_k: int = 1) -> None:
    # Builds keyword arguments for index.documents.search
    kwargs = {
        # Searches only within the "birds" namespace
        "namespace": NAMESPACE,
        # Limits number of returned matches (note: defaults to 1 here, unlike 5 earlier)
        "top_k": top_k,
        # Specifies the ranking query object(s) (lexical TextQuery/QueryStringQuery or DenseVectorQuery)
        "score_by": score_by,
        # Requests these fields back on each matched document
        "include_fields": ["bird_name", "body", "region"],
    }
    # Only adds a metadata/phrase filter when provided
    if flt is not None:
        kwargs["filter"] = flt
    # Runs the search and passes the response to show_results
    show_results(label, index.documents.search(**kwargs))


# 4. Single-term token match — "migration" (stemming matches "migrate" too)
# Lexical search for "migration" in body
run_search("4. Single-term 'migration'", [pinecone.TextQuery(query="migration", fields=["body"])])

# 5. Multi Field text search (bird name + body)
# Lexical search across bird_name and body
run_search("5. Multi Field text search (bird name + body)", [pinecone.TextQuery(query="arctic tern migration", fields=["bird_name", "body"])])

# 6. Requiring both terms
# Lucene query requiring both "migration" and "seasonal" in body (uppercase AND is safer)
run_search("6. Requiring both terms", [pinecone.QueryStringQuery(query="body:(migration and seasonal)")])

# Embeds the natural-language query into a single 1536-dim vector
query_vec = embed_texts(["birds that travel long distance each year"])[0]
# Ranks by vector similarity (check field name: schema uses "embedding", not "embeddings")
run_search(
    "7. Using vector search",
    [pinecone.DenseVectorQuery(field="embeddings", values=query_vec)],
    # Pre-filters candidates to documents containing the phrase "migration" in body
    flt={"body": {"$match_phrase": "migration"}},
)