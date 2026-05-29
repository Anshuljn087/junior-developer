from sentence_transformers import (
    SentenceTransformer
)


# =====================================================
# LOAD EMBEDDING MODEL
# =====================================================

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# =====================================================
# GENERATE SINGLE EMBEDDING
# =====================================================

def generate_embedding(
    text
):

    embedding = model.encode(
        text
    )

    return embedding


# =====================================================
# EMBED ALL CHUNKS
# =====================================================

def embed_chunks(
    chunks
):

    embedded_chunks = []


    for chunk in chunks:


        # =============================================
        # BUILD SEMANTIC EMBEDDING TEXT
        # =============================================

        embedding_text = f"""

        Type: {chunk.get('type')}

        Name: {chunk.get('name')}

        File: {chunk.get('file')}

        Content:

        {chunk.get('content')}
        """


        # =============================================
        # GENERATE VECTOR
        # =============================================

        embedding = generate_embedding(
            embedding_text
        )


        # =============================================
        # SAVE EMBEDDED CHUNK
        # =============================================

        embedded_chunks.append({

            "id":
                chunk.get("id"),

            "embedding":
                embedding,

            "metadata":
                chunk
        })


    return embedded_chunks


# =====================================================
# TEST
# =====================================================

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
                """
                function connectDB() {

                    mongoose.connect()
                }
                """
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
                """
                function loginUser() {

                    jwt.sign()
                }
                """
        }
    ]


    embedded = embed_chunks(
        chunks
    )


    print("\nEMBEDDED CHUNKS:\n")


    for chunk in embedded:


        print(

            chunk["id"],

            len(chunk["embedding"])
        )