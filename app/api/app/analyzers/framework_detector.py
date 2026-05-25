import json
from pathlib import Path


def detect_frameworks(repo_path):

    frameworks = set()

    package_json = Path(repo_path) / "package.json"

    if not package_json.exists():
        return []

    try:

        with open(package_json, "r", encoding="utf-8") as f:

            package_data = json.load(f)

    except Exception:
        return []


    dependencies = {}

    dependencies.update(
        package_data.get("dependencies", {})
    )

    dependencies.update(
        package_data.get("devDependencies", {})
    )


    # ==========================================
    # NEXTJS
    # ==========================================

    if "next" in dependencies:
        frameworks.add("nextjs")


    # ==========================================
    # EXPRESS
    # ==========================================

    if "express" in dependencies:
        frameworks.add("express")


    # ==========================================
    # NESTJS
    # ==========================================

    if "@nestjs/core" in dependencies:
        frameworks.add("nestjs")


    # ==========================================
    # REACT
    # ==========================================

    if "react-router-dom" in dependencies:
        frameworks.add("react")


    # ==========================================
    # ANGULAR
    # ==========================================

    if "@angular/core" in dependencies:
        frameworks.add("angular")


    # ==========================================
    # VUE
    # ==========================================

    if "vue" in dependencies:
        frameworks.add("vue")


    return list(frameworks)