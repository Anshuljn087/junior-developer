def build_edge_lookup(
    graph
):

    lookup = {}


    for edge in graph["edges"]:


        source = edge["source"]


        if source not in lookup:

            lookup[source] = []


        lookup[source].append(edge)


    return lookup


def trace_execution_flow(
    graph,
    start_node,
    visited=None
):

    if visited is None:

        visited = set()


    if start_node in visited:

        return []


    visited.add(start_node)


    lookup = build_edge_lookup(
        graph
    )


    edges = lookup.get(
        start_node,
        []
    )


    flow = []


    for edge in edges:


        target = edge["target"]


        flow.append({

            "source":
                edge["source"],

            "target":
                target,

            "type":
                edge["type"]
        })


        flow.extend(

            trace_execution_flow(

                graph,

                target,

                visited
            )
        )


    return flow

if __name__ == "__main__":
    graph = {

        "edges": [

            {
                "source":
                    "/api/blog/:slug",

                "target":
                    "GET",

                "type":
                    "handled_by"
            },

            {
                "source":
                    "GET",

                "target":
                    "connectDB",

                "type":
                    "calls"
            },

            {
                "source":
                    "connectDB",

                "target":
                    "db.ts",

                "type":
                    "defined_in"
            }
        ]
    }
    
    flow = trace_execution_flow(
        graph,
        "/api/blog/:slug"
    )

    print(flow)