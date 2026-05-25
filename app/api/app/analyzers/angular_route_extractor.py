from app.analyzers.typescript_analyzer import (
    get_node_text
)


def extract_angular_routes(

    node,

    code,

    routes=None
):

    if routes is None:

        routes = []


    if node.type == "object":


        object_text = (
            get_node_text(
                node,
                code
            )
        )


        if "component:" in object_text and "path:" in object_text:


            path = None


            for child in node.children:


                text = get_node_text(
                    child,
                    code
                )


                if "path:" in text:

                    path = (
                        text
                        .split(":")[1]
                        .replace('"', "")
                        .strip()
                    )


            routes.append({

                "type":
                    "route",

                "framework":
                    "angular",

                "method":
                    "CLIENT",

                "path":
                    f"/{path}",

                "handler":
                    None
            })


    for child in node.children:

        extract_angular_routes(

            child,

            code,

            routes
        )


    return routes