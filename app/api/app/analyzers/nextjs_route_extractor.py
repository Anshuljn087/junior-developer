from pathlib import Path
import re

def normalize_nextjs_route(
    repo_path,
    file_path
):

    relative_path = str(

        Path(file_path).relative_to(
            repo_path
        )

    )


    # =========================
    # REMOVE app/
    # =========================

    relative_path = relative_path.replace(
        "app/",
        ""
    )


    # =========================
    # REMOVE route.ts
    # =========================

    relative_path = relative_path.replace(
        "/route.ts",
        ""
    )


    # =========================
    # CONVERT [slug] -> :slug
    # =========================

    normalized = re.sub(

        r"\[([^\]]+)\]",

        r":\1",

        relative_path
    )


    return "/" + normalized

def extract_nextjs_routes(

    repo_path,

    file_path,

    analysis
):

    routes = []


    # =========================
    # ONLY route.ts FILES
    # =========================

    if not file_path.endswith(
        "route.ts"
    ):

        return routes


    normalized_path = (
        normalize_nextjs_route(

            repo_path,

            file_path
        )
    )


    exports = analysis["exports"]


    # =========================
    # HTTP METHODS
    # =========================

    valid_methods = [

        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE"
    ]


    for export in exports:


        if export["name"] in valid_methods:


            routes.append({

                "type":
                    "route",

                "framework":
                    "nextjs",

                "method":
                    export["name"],

                "path":
                    normalized_path,

                "handler":
                    export["name"],

                "file":
                    file_path
            })


    return routes

if __name__ == "__main__":
    
    analysis = {

    "exports": [

        {
            "name": "GET",
            "type": "function"
        }
    ]
}


routes = extract_nextjs_routes(

    repo_path=
    "./repositories/test-repo",

    file_path=
    "./repositories/test-repo/app/api/blog/[slug]/route.ts",

    analysis=analysis
)


print(routes)