from pathlib import Path


def resolve_import_path(
    repo_path,
    current_file,
    import_path
):

   

    if import_path.startswith("@/"):

        base_path = (
            Path(repo_path)
            / import_path.replace("@/", "")
        )

    else:

        current_dir = Path(
            current_file
        ).parent

        base_path = (
            current_dir / import_path
        ).resolve()


    possible_extensions = [
        ".ts",
        ".tsx",
        ".js",
        ".jsx"
    ]


    for extension in possible_extensions:

        full_path = Path(
            str(base_path) + extension
        )

        if full_path.exists():

            return str(
                full_path.resolve()
            )


    return None

def build_relationships(
    repository_index,
    repo_path
):

    relationships = []

    print("Building relationships...")
    for file_data in repository_index["files"]:

        current_file = file_data["path"]

        analysis = file_data["analysis"]


        for import_data in analysis["imports"]:

            import_source = (
                import_data["source"]
            )


            resolved_path = (
                resolve_import_path(
                    repo_path,
                    current_file,
                    import_source
                )
            )


            if resolved_path:

                relationships.append({

                    "source_file":
                        current_file,

                    "target_file":
                        resolved_path,

                    "type":
                        "imports"
                })

    print(f"Found {len(relationships)} relationships.")
    return relationships


if __name__ == "__main__":

    repo_path = "repositories/test-repo"

    current_file = (
        "repositories/test-repo/"
        "src/auth/auth.controller.ts"
    )

    import_path = "./auth.service"


    resolved = resolve_import_path(
        repo_path,
        current_file,
        import_path
    )

    print(resolved)