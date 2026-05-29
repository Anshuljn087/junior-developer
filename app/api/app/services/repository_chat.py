import os

from openai import OpenAI


from app.services.hybrid_retriever import (
    hybrid_retrieve
)

from app.services.embedding_pipeline import (
    model as embedding_model
)

from app.services.semantic_search import (
    build_vector_index
)

import os

from dotenv import (
    load_dotenv
)

from openai import OpenAI


load_dotenv()

# =========================================================
# GROQ CLIENT
# =========================================================

client = OpenAI(

    api_key=os.getenv(
        "GROQ_API_KEY"
    ),

    base_url="https://api.groq.com/openai/v1"
)


# =========================================================
# BUILD LLM CONTEXT
# =========================================================

def build_repository_context(
    retrieval_result
):

    # =====================================================
    # GRAPH CONTEXT
    # =====================================================

    graph_context = ""


    for edge in retrieval_result[
        "graph_context"
    ]:


        graph_context += f"""

        {edge['source']}
        --{edge['type']}-->
        {edge['target']}
        """


    # =====================================================
    # SEMANTIC CONTEXT
    # =====================================================

    semantic_context = ""


    for chunk in retrieval_result[
        "semantic_context"
    ]:


        metadata = chunk[
            "metadata"
        ]


        semantic_context += f"""

        ====================================================

        FILE:
        {metadata.get('file')}

        NAME:
        {metadata.get('name')}

        TYPE:
        {metadata.get('type')}

        CODE:

        {metadata.get('content')}

        ====================================================
        """


    # =====================================================
    # FINAL CONTEXT
    # =====================================================

    final_context = f"""

    ########################################################
    GRAPH CONTEXT
    ########################################################

    {graph_context}


    ########################################################
    SEMANTIC CONTEXT
    ########################################################

    {semantic_context}
    """


    return final_context


# =========================================================
# MAIN REPOSITORY CHAT
# =========================================================

def repository_chat(

    query,

    graph,

    embedded_chunks,

    vector_index,

    start_node=None
):


    # =====================================================
    # HYBRID RETRIEVAL
    # =====================================================

    retrieval_result = hybrid_retrieve(

        query=query,

        graph=graph,

        embedded_chunks=
            embedded_chunks,

        vector_index=
            vector_index,

        embedding_model=
            embedding_model,

        start_node=
            start_node
    )


    # =====================================================
    # BUILD CONTEXT
    # =====================================================

    repository_context = (
        build_repository_context(
            retrieval_result
        )
    )


    # =====================================================
    # LLM CALL
    # =====================================================

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        temperature=0.2,

        messages=[

            {

                "role": "system",

                "content": """
                You are an expert software
                architect and AI repository
                reasoning system.

                Analyze the repository carefully.

                Explain:
                - architecture
                - execution flow
                - bugs
                - dependencies
                - reasoning
                - fixes

                Use repository context heavily.
                """
            },

            {

                "role": "user",

                "content": f"""

                USER QUESTION:

                {query}


                REPOSITORY CONTEXT:

                {repository_context}
                """
            }
        ]
    )


    return response.choices[
        0
    ].message.content


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":


    from app.services.embedding_pipeline import (
        embed_chunks
    )


    # =====================================================
    # MOCK GRAPH
    # =====================================================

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
            },

            {

                "source":
                    "loginUser",

                "target":
                    "connectDB",

                "type":
                    "calls"
            }
        ]
    }


    # =====================================================
    # MOCK CHUNKS
    # =====================================================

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
                """
                async function loginUser() {

                    const token = jwt.sign(
                        payload,
                        SECRET
                    )

                    return token
                }
                """
        },


        {

            "id":
                "2",

            "type":
                "function",

            "name":
                "connectDB",

            "file":
                "db.ts",

            "content":
                """
                function connectDB() {

                    mongoose.connect(
                        process.env.MONGO_URL
                    )
                }
                """
        }
    ]


    # =====================================================
    # EMBED CHUNKS
    # =====================================================

    embedded_chunks = embed_chunks(
        chunks
    )


    # =====================================================
    # BUILD VECTOR INDEX
    # =====================================================

    vector_index = build_vector_index(
        embedded_chunks
    )


    # =====================================================
    # ASK QUESTION
    # =====================================================

    answer = repository_chat(

        query=
            "Explain how login authentication works",

        graph=
            graph,

        embedded_chunks=
            embedded_chunks,

        vector_index=
            vector_index,

        start_node=
            "/login"
    )


    print("\n")
    print("================================================")
    print("AI ANSWER")
    print("================================================")
    print("\n")

    print(answer)