from app.analyzers.typescript_analyzer import (
    get_node_text
)


def extract_react_routes(

    node,

    code,

    routes=None
):

    if routes is None:

        routes = []


    if node.type == "jsx_self_closing_element":


        jsx_text = (
            get_node_text(
                node,
                code
            )
        )


        if jsx_text.startswith(
            "<Route"
        ):


            path = None


            if 'path="' in jsx_text:

                path = (
                    jsx_text
                    .split('path="')[1]
                    .split('"')[0]
                )


            routes.append({

                "type":
                    "route",

                "framework":
                    "react",

                "method":
                    "CLIENT",

                "path":
                    path,

                "handler":
                    None
            })


    for child in node.children:

        extract_react_routes(

            child,

            code,

            routes
        )


    return routes