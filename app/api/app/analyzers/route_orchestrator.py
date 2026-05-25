from app.analyzers.nextjs_route_extractor import (
    extract_nextjs_routes
)

from app.analyzers.express_route_extractor import (
    extract_express_routes
)

from app.analyzers.nestjs_route_extractor import (
    extract_nestjs_routes
)

from app.analyzers.react_route_extractor import (
    extract_react_routes
)

from app.analyzers.angular_route_extractor import (
    extract_angular_routes
)

from app.analyzers.vue_route_extractor import (
    extract_vue_routes
)


def extract_routes(

    frameworks,

    repo_path,

    file_path,

    analysis,

    tree,

    code
):

    routes = []


    # ==========================================
    # NEXTJS
    # ==========================================

    if "nextjs" in frameworks:

        routes.extend(

            extract_nextjs_routes(

                repo_path,

                file_path,

                analysis
            )
        )


    # ==========================================
    # EXPRESS
    # ==========================================

    if "express" in frameworks:

        routes.extend(

            extract_express_routes(

                tree.root_node,

                code
            )
        )


    # ==========================================
    # NESTJS
    # ==========================================

    if "nestjs" in frameworks:

        routes.extend(

            extract_nestjs_routes(

                tree.root_node,

                code
            )
        )


    # ==========================================
    # REACT
    # ==========================================

    if "react" in frameworks:

        routes.extend(

            extract_react_routes(

                tree.root_node,

                code
            )
        )


    # ==========================================
    # ANGULAR
    # ==========================================

    if "angular" in frameworks:

        routes.extend(

            extract_angular_routes(

                tree.root_node,

                code
            )
        )


    # ==========================================
    # VUE
    # ==========================================

    if "vue" in frameworks:

        routes.extend(

            extract_vue_routes(

                tree.root_node,

                code
            )
        )


    return routes