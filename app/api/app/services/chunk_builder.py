import uuid


def generate_chunk_id():

    return str(
        uuid.uuid4()
    )


def build_chunks(
    repository_index
):

    chunks = []


    for file_data in repository_index["files"]:


        analysis = (
            file_data["analysis"]
        )


        functions = analysis.get(
            "functions",
            []
        )


        for function in functions:


            chunk = {

                "id":
                    generate_chunk_id(),

                "type":
                    "function",

                "name":
                    function["name"],

                "file":
                    file_data["path"],

                "content":
                    function["content"],

                "metadata": {

                    "calls":
                        function.get(
                            "calls",
                            []
                        ),

                    "imports":
                        analysis.get(
                            "imports",
                            []
                        )
                }
            }


            chunks.append(
                chunk
            )


    return chunks