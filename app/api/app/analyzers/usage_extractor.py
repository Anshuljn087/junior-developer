from app.analyzers.typescript_analyzer import (
    parse_typescript,
    get_node_text
)

def extract_call_relationships(

    node,

    code,

    current_function=None,

    relationships=None
):

    if relationships is None:

        relationships = []


    # =====================================
    # FUNCTION DECLARATION
    # =====================================

    if node.type == "function_declaration":


        for child in node.children:


            if child.type == "identifier":

                current_function = (
                    get_node_text(
                        child,
                        code
                    )
                )


    # =====================================
    # FUNCTION CALL
    # =====================================

    if node.type == "call_expression":


        for child in node.children:

            print(
                child.type,
                "=>",
                get_node_text(
                    child,
                    code
                )
            )

            if child.type == "identifier":


                callee = get_node_text(
                    child,
                    code
                )


                if current_function:

                    relationships.append({

                        "caller":
                            current_function,

                        "callee":
                            callee
                    })
            elif child.type == "member_expression":

                callee = get_node_text(
                    child,
                    code
                )

                if current_function:

                    relationships.append({

                        "caller":
                            current_function,

                        "callee":
                            callee
                    })


    # =====================================
    # RECURSION
    # =====================================

    for child in node.children:

        extract_call_relationships(

            child,

            code,

            current_function,

            relationships
        )


    return relationships

def analyze_usage(code):

    tree = parse_typescript(
        code
    )

    return extract_call_relationships(
        tree.root_node,
        code
    )
    
if __name__ == "__main__":

    from tree_sitter_languages import (
        get_parser
    )

    parser = get_parser("typescript")


    code = '''
    async function GET() {

        await connectDB()

        Blog.findOne()

        console.log("hello")
    }
    '''


    tree = parser.parse(
        bytes(code, "utf8")
    )


    relationships = (
        extract_call_relationships(
            tree.root_node,
            code
        )
    )


    print(relationships)