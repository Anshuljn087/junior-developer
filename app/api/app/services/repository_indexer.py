from pathlib import Path
from app.analyzers.typescript_analyzer import (
    analyze_typescript
)

def find_typescript_files(repo_path: str):

    extensions = [
        ".ts",
        ".tsx",
        ".js",
        ".jsx"
    ]

    files = []

    for path in Path(repo_path).rglob("*"):

        if (
            path.is_file()
            and path.suffix in extensions
        ):

            files.append(str(path))

    return files

def read_file(file_path: str):
    """
    Read file content
    """

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    return content

def index_repository(repo_path: str):

    files = find_typescript_files(
        repo_path
    )

    repository_index = {
        "files": []
    }


    for file_path in files:

        try:

            code = read_file(file_path)

            analysis = analyze_typescript(
                code
            )

            repository_index["files"].append({

                "path": file_path,

                "analysis": analysis
            })


        except Exception as e:

            print(
                f"ERROR: {file_path}"
            )

            print(e)


    return repository_index


if __name__ == "__main__":

    repo_path = "./repositories/company-portfolio"

    result = index_repository(
        repo_path
    )

    print(result)