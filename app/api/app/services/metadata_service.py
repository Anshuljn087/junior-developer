import re
pattern = r"^.*?\b(def|function|fn|func|public|private|static|void|int|float)?\s+([a-zA-Z_]\w*)\s*\(.*\).*$"
def extract_metadata(content: str):
    imports = []
    exports = []
    functions = []
    classes = []
    
    lines = content.splitlines()
    for line in lines:
        line = line.strip()
        if line.startswith("import "):
            imports.append(line)
        elif line.startswith("export "):
            exports.append(line)
        elif re.match(pattern, line):
            functions.append(line)
        elif 'class' in line:
            classes.append(line)
    
    return {
        "imports": imports,
        "exports": exports,
        "functions": functions,
        "classes": classes
    }