from app.analyzers.typescript_analyzer import (
    get_node_text
)


HTTP_DECORATORS = [

    "Get",
    "Post",
    "Put",
    "Patch",
    "Delete"
]


def extract_nestjs_routes(

    node,

    code,

    routes=None,

    controller_path=""
):

    if routes is None:

        routes = []


    # =====================================
    # CONTROLLER
    # =====================================

    if node.type == "decorator":


        decorator_text = (
            get_node_text(
                node,
                code
            )
        )


        if decorator_text.startswith(
            "@Controller"
        ):

            controller_path = (
                decorator_text
                .split("(")[1]
                .split(")")[0]
                .replace('"', "")
            )


    # =====================================
    # METHOD
    # =====================================

    if node.type == "method_definition":


        method_name = None

        route_method = None

        route_path = ""


        for child in node.children:


            if child.type == "property_identifier":

                method_name = (
                    get_node_text(
                        child,
                        code
                    )
                )


            elif child.type == "decorator":

                decorator = (
                    get_node_text(
                        child,
                        code
                    )
                )


                for http_method in HTTP_DECORATORS:


                    if decorator.startswith(
                        f"@{http_method}"
                    ):

                        route_method = (
                            http_method.upper()
                        )


                        if "(" in decorator:

                            route_path = (
                                decorator
                                .split("(")[1]
                                .split(")")[0]
                                .replace('"', "")
                            )


        if route_method:

            routes.append({

                "type":
                    "route",

                "framework":
                    "nestjs",

                "method":
                    route_method,

                "path":
                    f"/{controller_path}/{route_path}",

                "handler":
                    method_name
            })


    for child in node.children:

        extract_nestjs_routes(

            child,

            code,

            routes,

            controller_path
        )


    return routes