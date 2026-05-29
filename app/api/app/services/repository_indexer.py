from pathlib import Path
import json

from app.services.relationship_builder import (
    build_relationships
)

from app.analyzers.usage_extractor import (
    analyze_usage
)

from app.services.symbol_resolver import (
    resolve_symbols
)

from app.analyzers.framework_detector import (
    detect_frameworks
)

from app.analyzers.route_orchestrator import (
    extract_routes
)

from app.analyzers.typescript_analyzer import (
    analyze_typescript,
    parse_typescript
)

from app.services.graph_builder import (
    build_graph
)

from app.services.chunk_builder import (
    build_chunks
)


# =========================================================
# FILE DISCOVERY
# =========================================================

def find_typescript_files(
    repo_path: str
):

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

            and

            path.suffix in extensions
        ):

            files.append(
                str(path)
            )


    return files


# =========================================================
# FILE READER
# =========================================================

def read_file(
    file_path: str
):

    with open(

        file_path,

        "r",

        encoding="utf-8"
    ) as f:

        content = f.read()


    return content


# =========================================================
# MAIN REPOSITORY INDEXER
# =========================================================

def index_repository(
    repo_path: str
):

    # =====================================================
    # DISCOVER FILES
    # =====================================================

    files = find_typescript_files(
        repo_path
    )


    # =====================================================
    # DETECT FRAMEWORKS
    # =====================================================

    frameworks = detect_frameworks(
        repo_path
    )


    print("\nFRAMEWORKS DETECTED:")
    print(frameworks)


    # =====================================================
    # MAIN REPOSITORY OBJECT
    # =====================================================

    repository_index = {

        "frameworks":
            frameworks,

        "files": [],

        "relationships": [],

        "resolved_calls": [],

        "graph": {},

        "chunks": []
    }


    # =====================================================
    # PHASE 1
    # FILE ANALYSIS
    # =====================================================

    for file_path in files:


        print("\n===================================")
        print(f"PROCESSING: {file_path}")
        print("===================================")


        try:

            # =============================================
            # READ FILE
            # =============================================

            code = read_file(
                file_path
            )


            # =============================================
            # PARSE AST
            # =============================================

            tree = parse_typescript(
                code
            )


            # =============================================
            # GENERIC ANALYSIS
            # =============================================

            analysis = analyze_typescript(
                code
            )


            # =============================================
            # CALL EXTRACTION
            # =============================================

            calls = analyze_usage(
                code
            )

            analysis["calls"] = calls


            # =============================================
            # ROUTE EXTRACTION
            # =============================================

            routes = extract_routes(

                frameworks,

                repo_path,

                file_path,

                analysis,

                tree,

                code
            )

            analysis["routes"] = routes


            # =============================================
            # SAVE FILE ANALYSIS
            # =============================================

            repository_index["files"].append({

                "path":
                    file_path,

                "analysis":
                    analysis
            })


            print("\nROUTES:")
            print(routes)

            print("\nCALLS:")
            print(calls)


        except Exception as e:


            print(
                f"\nERROR PROCESSING: {file_path}"
            )

            print(e)


    # =====================================================
    # PHASE 2
    # GLOBAL REPOSITORY INTELLIGENCE
    # =====================================================


    # =====================================================
    # RELATIONSHIPS
    # =====================================================

    print("\n===================================")
    print("BUILDING RELATIONSHIPS")
    print("===================================")

    relationships = build_relationships(

        repository_index,

        repo_path
    )

    repository_index[
        "relationships"
    ] = relationships


    # =====================================================
    # SYMBOL RESOLUTION
    # =====================================================

    print("\n===================================")
    print("RESOLVING SYMBOLS")
    print("===================================")

    resolved_calls = resolve_symbols(
        repository_index
    )

    repository_index[
        "resolved_calls"
    ] = resolved_calls


    # =====================================================
    # GRAPH BUILDING
    # =====================================================

    print("\n===================================")
    print("BUILDING GRAPH")
    print("===================================")

    graph = build_graph(
        repository_index
    )

    repository_index[
        "graph"
    ] = graph


    # =====================================================
    # CHUNK BUILDING
    # =====================================================

    print("\n===================================")
    print("BUILDING CHUNKS")
    print("===================================")

    chunks = build_chunks(
        repository_index
    )

    repository_index[
        "chunks"
    ] = chunks


    return repository_index


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    repo_path = "./repositories/company-portfolio"


    result = index_repository(
        repo_path
    )


    # =====================================================
    # FINAL OUTPUT
    # =====================================================

    print("\n===================================")
    print("FINAL REPOSITORY INDEX")
    print("===================================")

    print(

        json.dumps(

            result,

            indent=2,

            default=str
        )
    )