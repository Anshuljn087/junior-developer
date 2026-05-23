def build_graph(
    repository_index
):

    graph = {

        "nodes": [],

        "edges": []
    }


    # ===================================
    # FILE NODES
    # ===================================

    for file_data in repository_index["files"]:

        file_path = file_data["path"]

        graph["nodes"].append({

            "id": file_path,

            "type": "file"
        })


        # ===================================
        # EXPORT NODES
        # ===================================

        exports = (
            file_data["analysis"]["exports"]
        )


        for export in exports:

            graph["nodes"].append({

                "id":
                    export["name"],

                "type":
                    export["type"]
            })


            # FILE -> EXPORT EDGE

            graph["edges"].append({

                "source":
                    file_path,

                "target":
                    export["name"],

                "type":
                    "exports"
            })


    # ===================================
    # IMPORT RELATIONSHIPS
    # ===================================

    for relationship in (
        repository_index["relationships"]
    ):

        graph["edges"].append({

            "source":
                relationship["source_file"],

            "target":
                relationship["target_file"],

            "type":
                relationship["type"]
        })


    return graph