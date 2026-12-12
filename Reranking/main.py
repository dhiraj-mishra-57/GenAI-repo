import os
import tempfile
from getpass import getpass

import pandas as pd
import requests
from dotenv import load_dotenv
from pinecone import DenseVectorQuery, Pinecone, RerankModel, SchemaBuilder

load_dotenv()

pc_api_key = os.environ.get("PINECONE_API_KEY")

# Initialize client
pc = Pinecone(
    api_key=pc_api_key,
    # You can remove this parameter for your own projects
    source_tag="pinecone_examples:docs:pinecone_reranker",
)

# Create query and documents
query = "Tell me about Apple's products"
documents = [
    "Apple is a popular fruit known for its sweetness and crisp texture.",
    "Apple is known for its innovative products like the iPhone.",
    "Many people enjoy eating apples as a healthy snack.",
    "Apple Inc. has revolutionized the tech industry with its sleek designs and user-friendly interfaces.",
    "An apple a day keeps the doctor away, as the saying goes.",
]

# Perform reranking to get top_n results based on the query
reranked_results = pc.inference.rerank(
    model=RerankModel.Bge_Reranker_V2_M3,
    query=query,
    documents=documents,
    top_n=3,
    return_documents=True,
)

def show_reranked_results(query, matches):
    """A utility function to print our reranked results"""
    print(f"Query: {query}")
    print("Reranked Results:")
    for i, match in enumerate(matches):
        print(f"{str(i + 1).rjust(4)}. Score: {match.score}")
        print(f"      Document: {match.document['text']}")
        print("")


# Note the reranker ranks Apple the company over apple the fruit based on the context of the query
show_reranked_results(query, reranked_results.data)


# Get cloud and region settings
cloud = os.getenv("PINECONE_CLOUD", "aws")
region = os.getenv("PINECONE_REGION", "us-east-1")

# Define where the index is deployed
deployment = {"deployment_type": "managed", "cloud": cloud, "region": region}

# Define index name and namespace
index_name = "pinecone-reranker"
namespace = "medical-notes"

if pc.has_index(name=index_name):
    pc.delete_index(name=index_name)

# Define the index schema: a single dense vector field to search by
schema = (
    SchemaBuilder()
    .add_dense_vector_field("embedding", dimension=384, metric="cosine")
    .build()
)

# Create a new index using the Documents API schema
pc.indexes.create(
    name=index_name,
    schema=schema,
    deployment=deployment,
)

with tempfile.TemporaryDirectory() as tmpdirname:
    # Construct the full path for the file within the temporary directory.
    file_path = os.path.join(tmpdirname, "sample_notes_data.jsonl")

    # Download the file from github
    url = "https://raw.githubusercontent.com/pinecone-io/examples/refs/heads/main/docs/data/sample_notes_data.jsonl"
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for any HTTP errors.

    # Write the file content to the temporary directory.
    with open(file_path, "wb") as f:
        f.write(response.content)

    df = pd.read_json(file_path, orient="records", lines=True)

# Show head of the DataFrame
df.head()

# Instantiate an index client
index = pc.index(name=index_name)

# Convert each row into a document: the precomputed embedding plus its metadata fields
documents = [
    {"_id": row["id"], "embedding": row["values"], **row["metadata"]}
    for row in df.to_dict(orient="records")
]

# Field names to request back from search — the Documents API only returns
# fields explicitly listed in `include_fields`
metadata_fields = sorted(
    {key for doc in documents for key in doc if key not in ("_id", "embedding")}
)

# Upsert documents into the index
index.documents.upsert(namespace=namespace, documents=documents)