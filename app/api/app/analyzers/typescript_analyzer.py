from tree_sitter_languages import get_parser

parser = get_parser("typescript")


# =========================================
# PARSE TYPESCRIPT
# =========================================

def parse_typescript(code: str):

    tree = parser.parse(
        bytes(code, "utf8")
    )

    return tree


# =========================================
# GET NODE TEXT
# =========================================

def get_node_text(node, code):

    return code[
        node.start_byte:node.end_byte
    ]


# =========================================
# EXTRACT IMPORT
# =========================================

def extract_import(node, code):

    import_entry = {
        "symbols": [],
        "source": None
    }

    for child in node.children:

        child_text = get_node_text(
            child,
            code
        )

        # SOURCE
        if child.type == "string":

            import_entry["source"] = (
                child_text
                .replace('"', '')
                .replace("'", "")
            )

        # IMPORT SYMBOLS
        if child.type == "import_clause":

            import_entry["symbols"].append(
                child_text
            )

    return import_entry


# =========================================
# EXTRACT CLASS
# =========================================

def extract_class(node, code):

    class_entry = {
        "name": None,
        "methods": []
    }

    for child in node.children:

        # CLASS NAME
        if child.type == "type_identifier":

            class_entry["name"] = get_node_text(
                child,
                code
            )

        # CLASS BODY
        if child.type == "class_body":

            for body_child in child.children:

                if body_child.type == "method_definition":

                    for method_child in body_child.children:

                        if method_child.type == "property_identifier":

                            class_entry["methods"].append(
                                get_node_text(
                                    method_child,
                                    code
                                )
                            )

    return class_entry


# =========================================
# EXTRACT FUNCTION
# =========================================

def extract_function(node, code):

    function_entry = {
        "name": None,
        "async": False
    }

    for child in node.children:

        if child.type == "identifier":

            function_entry["name"] = get_node_text(
                child,
                code
            )

        if child.type == "async":

            function_entry["async"] = True

    return function_entry


# =========================================
# MAIN TRAVERSAL
# =========================================

def traverse(node, code, result):


    # IMPORTS
    if node.type == "import_statement":

        result["imports"].append(
            extract_import(
                node,
                code
            )
        )


    # CLASSES
    elif node.type == "class_declaration":

        result["classes"].append(
            extract_class(
                node,
                code
            )
        )


    # FUNCTIONS
    elif node.type == "function_declaration":

        result["functions"].append(
            extract_function(
                node,
                code
            )
        )


    # RECURSION
    for child in node.children:

        traverse(
            child,
            code,
            result
        )


# =========================================
# ANALYZE TYPESCRIPT
# =========================================

def analyze_typescript(code: str):

    tree = parse_typescript(code)

    result = {
        "imports": [],
        "classes": [],
        "functions": []
    }

    traverse(
        tree.root_node,
        code,
        result
    )

    return result


# =========================================
# MAIN
# =========================================

if __name__ == "__main__":

    code = '''
    import { AuthService } from "./auth.service"
    import React from "react"

    export class AuthController {

        async login() {}

        refreshToken() {}
    }

    function helperFunction() {
        return true
    }
    '''

    result = analyze_typescript(code)

    print(result)