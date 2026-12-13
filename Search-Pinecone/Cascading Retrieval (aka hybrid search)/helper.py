def print_hits(results):
    for hit in results["result"]["hits"]:
        print(
            f"id: {hit['id']}, score: {round(hit['score'], 2)} text: {hit['fields']['chunk_text']}"
        )


def merge_chunks(h1, h2):
    """Get the unique hits from two search results and return them as single array of {'_id', 'chunk_text'} dicts, printing each dict on a new line."""
    # Deduplicate by _id
    deduped_hits = {
        hit["id"]: hit for hit in h1["result"]["hits"] + h2["result"]["hits"]
    }.values()
    
    # Sort by _score descending
    sorted_hits = sorted(deduped_hits, key=lambda x: x["score"], reverse=True)
    # Transform to format for reranking
    result = [
        {
            "_id": hit["id"],
            "chunk_text": hit["fields"]["chunk_text"],
            "_score": hit["score"],
        }
        for hit in sorted_hits
    ]
    return result