from app.services.query_engine import (
    trace_execution_flow
)

from app.services.semantic_search import (
    semantic_search
)


def hybrid_retrieve(
    query,
    graph,
    embedded_chunks,
    vector_index,
    embedding_model,
    start_node=None
):

    # =====================================
    # GRAPH CONTEXT
    # =====================================

    graph_context = []

    if start_node:

        graph_context = (
            trace_execution_flow(
                graph,
                start_node
            )
        )


    # =====================================
    # VECTOR CONTEXT
    # =====================================

    semantic_results = (
        semantic_search(
            query=query,
            embedded_chunks=
                embedded_chunks,
            index=
                vector_index,
            embedding_model=
                embedding_model,
            top_k=5
        )
    )


    # =====================================
    # COMBINED CONTEXT
    # =====================================

    return {
        "graph_context":
            graph_context,
        "semantic_context":
            semantic_results
    }
    
if __name__ == "__main__":
    from app.services.embedding_pipeline import (
        embed_chunks,
        model
    )

    from app.services.semantic_search import (
        build_vector_index
    )
    
    graph = {

        "edges": [

            {
                "source":
                    "/login",

                "target":
                    "loginUser",

                "type":
                    "handled_by"
            },

            {
                "source":
                    "loginUser",

                "target":
                    "jwt.sign",

                "type":
                    "calls"
            }
        ]
    }
    
    chunks = [
        {

            "id":
                "1",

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
    
    vector_index = build_vector_index(
        embedded_chunks
    )
    
    results = hybrid_retrieve(

        query=
            "JWT authentication",

        graph=
            graph,

        embedded_chunks=
            embedded_chunks,

        vector_index=
            vector_index,

        embedding_model=
            model,

        start_node=
            "/login"
    )
    
    