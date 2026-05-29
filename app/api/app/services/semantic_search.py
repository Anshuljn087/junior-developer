import faiss
import numpy as np
from app.services.embedding_pipeline import (

    embed_chunks,

    model
)


def build_vector_index(
    embedded_chunks
):

    vectors = []


    for chunk in embedded_chunks:

        vectors.append(
            chunk["embedding"]
        )


    vectors = np.array(
        vectors
    ).astype("float32")


    dimension = vectors.shape[1]


    index = faiss.IndexFlatL2(
        dimension
    )


    index.add(
        vectors
    )


    return index


def semantic_search(

    query,

    embedded_chunks,

    index,

    embedding_model,

    top_k=5
):

    query_embedding = (
        embedding_model.encode(
            query
        )
    )


    query_embedding = np.array(

        [query_embedding]

    ).astype("float32")


    distances, indices = index.search(

        query_embedding,

        top_k
    )


    results = []


    for idx in indices[0]:

        results.append(

            embedded_chunks[idx]
        )


    return results

if __name__ == "__main__":
    chunks = [

        {

            "id":
                "1",

            "type":
                "function",

            "name":
                "connectDB",

            "file":
                "db.ts",

            "content":
                "function connectDB() { mongoose.connect() }"
        },

        {

            "id":
                "2",

            "type":
                "function",

            "name":
                "loginUser",

            "file":
                "auth.ts",

            "content":
                "function loginUser() { jwt.sign() }"
        }
    ]


    embedded_chunks = embed_chunks(
        chunks
    )


    index = build_vector_index(
        embedded_chunks
    )


    results = semantic_search(

        query="JWT authentication",

        embedded_chunks=embedded_chunks,

        index=index,

        embedding_model=model,

        top_k=2
    )


    print(results)