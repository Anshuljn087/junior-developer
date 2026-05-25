from app.analyzers.typescript_analyzer import (
    get_node_text
)
from tree_sitter_languages import (
        get_parser
)

HTTP_METHODS = [

    "get",
    "post",
    "put",
    "patch",
    "delete"
]


def extract_express_routes(

    node,

    code,

    routes=None
):

    if routes is None:

        routes = []


    if node.type == "call_expression":


        method = None
        path = None
        handler = None


        for child in node.children:


            # app.get()

            if child.type == "member_expression":

                expression = (
                    get_node_text(
                        child,
                        code
                    )
                )


                for http_method in HTTP_METHODS:

                    if expression.endswith(
                        f".{http_method}"
                    ):

                        method = (
                            http_method.upper()
                        )


            # arguments

            elif child.type == "arguments":


                identifiers = []


                for arg in child.children:


                    if arg.type == "string":

                        path = (
                            get_node_text(
                                arg,
                                code
                            )
                            .replace('"', "")
                        )


                    elif arg.type == "identifier":

                        identifiers.append(

                            get_node_text(
                                arg,
                                code
                            )
                        )


                if identifiers:

                    handler = identifiers[-1]


        if method and path:

            routes.append({

                "type":
                    "route",

                "framework":
                    "express",

                "method":
                    method,

                "path":
                    path,

                "handler":
                    handler
            })


    for child in node.children:

        extract_express_routes(

            child,

            code,

            routes
        )


    return routes

if __name__ == "__main__":
        

    parser = get_parser(
        "typescript"
    )


    code = '''
    app.get("/users", getUsers)

    router.post("/login", loginUser)

    fastify.put("/products", updateProduct)
    '''


    tree = parser.parse(
        bytes(code, "utf8")
    )


    routes = extract_express_routes(

        tree.root_node,

        code
    )


    print(routes)