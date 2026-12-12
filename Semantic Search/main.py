import os
from typing import List

from datasets import load_dataset
from dotenv import load_dotenv
from pinecone import Pinecone
from tqdm import tqdm

from sample_dataset import generate_dataset

load_dotenv()

api_key = os.environ.get("PINECONE_API_KEY")

pc = Pinecone(
    api_key=api_key,
    source_tag="pinecone_example"
)

index_name = "semantic-search"

# pc.delete_index(name=index_name)

if not pc.has_index(index_name):
    pc.create_index_for_model(
        name=index_name,
        cloud="aws",
        region="us-east-1",
        embed={
            "model": "multilingual-e5-large",
            "field_map": {"text": "chunk_text"}
        }
    )

# Initialize index client
index = pc.Index(name=index_name)

# View index stats
# print(index.describe_index_stats())

keywords = ["park"]

def simple_keyword_filter(sentence, keywords):
    # filter for a list of keywords by sentence
    # This is really just for making a toy example quickly, not useful for production.
    for keyword in keywords:
        if keyword in sentence:
            return True
    return False

def transform_dataset_for_pinecone(dataset, use_filter=True):
    # rows = List(dataset)
    rows = dataset

    if use_filter:
        translation_pairs = [row for row in rows if simple_keyword_filter(row["translation"]["en"], keywords)]
    else:
        translation_pairs = rows

    # Build records formatted for Pinecone integrated inference (chunk_text -> embedding)
    records = []
    for idx, row in enumerate(rows):
        records.append(
            {
                "id": str(idx),
                "chunk_text": row["translation"]["en"],
                "lang": "en",
            })

    return records


# specify that we want the english-spanish translation pairs
tatoeba = generate_dataset()

records = transform_dataset_for_pinecone(tatoeba)

batch_size = 2
namespace = "english-sentences"

# We upsert in batches of 96 to avoid hitting the embedding model's rate limit.
# Libraries like backoff can be used here to handler large embedding jobs.

# for start in tqdm(range(0, len(records), batch_size), "Upserting records batch: "):
#     index.upsert_records(
#         records=records[start : start + batch_size], namespace=namespace
#     )


# search_query = "I want to go to the park and relax"
# results = index.search(namespace=namespace, query={"top_k": 3, "inputs": {"text": search_query}})

# for result in results["result"]["hits"]:
#     print(f"Sentence: {result['fields']['chunk_text']} Semantic Similarity Score: {result['score']}\n")

search_query = "I need a place to park"

results = index.search(
    namespace=namespace, query={"top_k": 2, "inputs": {"text": search_query}}
)

for result in results["result"]["hits"]:
    print(
        f"Sentence: {result['fields']['chunk_text']} Semantic Similarity Score: {result['score']}\n"
    )