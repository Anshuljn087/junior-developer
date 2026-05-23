def build_file_lookup(
    repository_index
):

    lookup = {}


    for file_data in repository_index["files"]:

        lookup[
            file_data["path"]
        ] = file_data


    return lookup



def resolve_symbols(
    repository_index
):

    resolved_calls = []


    file_lookup = build_file_lookup(
        repository_index
    )


    relationships = (
        repository_index["relationships"]
    )


    # =====================================
    # IMPORT RELATIONSHIPS
    # =====================================

    for relationship in relationships:


        source_file = (
            relationship["source_file"]
        )

        target_file = (
            relationship["target_file"]
        )


        source_data = (
            file_lookup[source_file]
        )

        target_data = (
            file_lookup[target_file]
        )


        calls = (
            source_data["analysis"]["calls"]
        )

        exports = (
            target_data["analysis"]["exports"]
        )


        # =====================================
        # MATCH CALLS TO EXPORTS
        # =====================================

        for call in calls:


            for export in exports:


                if (
                    call["callee"]
                    ==
                    export["name"]
                ):


                    resolved_calls.append({

                        "caller":
                            call["caller"],

                        "callee":
                            call["callee"],

                        "defined_in":
                            target_file
                    })


    return resolved_calls