Semantic Search
In this walkthrough, we'll learn how to use Pinecone for semantic search using a multilingual translation dataset.

We'll grab English sentences and search over a corpus of related sentences, aiming to find the relevant subset to our query.

Semantic search is a form of retrieval that allows you to find documents that are similar in meaning to a given query, irrespective of the words used in each query.

Semantic search is often in opposition to lexical search, where keywords are used to identify relevant documents to a given query, though it doesn't have to always be this way!

It's super helpful for applications that require an understanding of a query's intent (such as when a user queries with a question over a corpus), or for when traditional lexical search doesn't work (such as in multimodal or multilingual applications).

To begin, let's install the following libraries: