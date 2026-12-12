# List of sample bird records to index and search
sample_birds = [
    {
        # Unique document ID in Pinecone
        "_id": "b1",
        # Indexed text field for bird common name
        "bird_name": "Arctic Tern",
        # Indexed text field for description
        "body": "Undertakes the longest known migration of any bird, flying pole to pole every year.",
        # Filterable/retrievable metadata field indicating habitat region
        "region": "polar",
    },
    {
        "_id": "b2",
        "bird_name": "Barn Swallow",
        "body": "Agile aerial insectivore known for long seasonal migration across continents.",
        "region": "global",
    },
    {
        "_id": "b3",
        "bird_name": "Peregrine Falcon",
        "body": "High-speed raptor famous for steep dives; some northern populations migrate south for winter.",
        "region": "temperate",
    },
    {
        "_id": "b4",
        "bird_name": "Emperor Penguin",
        "body": "Flightless seabird adapted to extreme Antarctic ice; does not fly long-distance migration routes.",
        "region": "antarctic",
    },
]
