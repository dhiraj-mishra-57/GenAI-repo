import os

from pinecone import Pinecone
from dotenv import load_dotenv

from sample_dataset import sample_ds

load_dotenv()

def print_hits(results):
    for hit in results["result"]["hits"]:
        print(
            f"id: {hit['id']}, score: {round(hit['score'], 2)} text: {hit['fields']['chunk_text']}"
        )

    if len(results["result"]["hits"]) == 0:
        print("No results found")


pc_api_key = os.environ.get("PINECONE_API_KEY")
pc = Pinecone(api_key=pc_api_key, source_tag="pinecone_examples:docs:lexical_search")

index_name = "lexical-search"

if not pc.has_index(index_name):
    pc.create_index_for_model(
        name=index_name,
        cloud="aws",
        region="us-east-1",
        embed={
            "model": "pinecone-sparse-english-v0",
            "field_map":{"text": "chunk_text"}
        }
    )

index = pc.Index(name=index_name)

namespace = "headlines"
# index.upsert_records(records=sample_ds, namespace=namespace)

# print(index.describe_index_stats())

# search_query = "2023 financial data about Apple"

# results = index.search(
#     namespace=namespace, query={"top_k": 3, "inputs": {"text": search_query}}
# )

# print_hits(results)
# print("=" * 25)

# results = index.search(
#     namespace=namespace,
#     query={"top_k": 3, "inputs": {"text": search_query}},
#     rerank={"model": "bge-reranker-v2-m3", "rank_fields": ["chunk_text"]},
# )

# print_hits(results)

pc.delete_index(name=index_name)
