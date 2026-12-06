#!/usr/bin/env python3
"""Generate concise, inventory-based navigation guides for dragon-rider."""

from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2] / "data" / "dragon-rider"
NS = {"m": "http://maven.apache.org/POM/4.0.0"}


def module_description(directory: Path) -> str:
    pom = directory / "pom.xml"
    if not pom.is_file():
        return ""
    project = ET.parse(pom).getroot()
    description = (project.findtext("m:description", default="", namespaces=NS) or "").strip()
    if description:
        return description.replace("\n", " ")[:180]
    source = directory / "src/main/java"
    names = sorted(p.stem for p in source.rglob("*.java") if p.stem != "package-info") if source.exists() else []
    return "Java types: " + ", ".join(names[:5]) + (" (and others)" if len(names) > 5 else "") if names else "See pom.xml for module configuration."


def guide(directory: Path) -> str:
    rel = directory.relative_to(ROOT)
    children = sorted(p.name for p in directory.iterdir() if p.is_dir())
    files = sorted(p for p in directory.iterdir() if p.is_file() and p.name != "AGENTS.md")
    lines = [f"# {'.' if directory == ROOT else rel.as_posix()}", "",
             f"Location: `{rel.as_posix() if directory != ROOT else 'dragon-rider'}/`."]
    if directory == ROOT:
        lines.append("Maven reactor: `pom.xml`; modules below include core, storage backends, web console/API, security, strategy, utilities, and tests.")
    elif directory.parent == ROOT:
        lines.append("Module (`pom.xml`): " + module_description(directory))
    if children:
        lines.append("Child directories: " + ", ".join(f"`{name}/`" for name in children) + ".")
    if files:
        names = [p.name for p in files]
        if len(names) <= 16:
            lines.append("Files: " + ", ".join(f"`{name}`" for name in names) + ".")
        else:
            lines.append(f"Files ({len(names)}): " + ", ".join(f"`{name}`" for name in names[:12]) + ", …")
    if rel.as_posix() == "dragon-rider-web":
        lines.append("Web console servlet: `src/main/java/org/dragonrider/web/DragonRiderServlet.java`; dispatcher: `DragonRiderDispatcherServlet.java` in the same package.")
    if rel.as_posix() == "dragon-rider-web/src/main/java/org/dragonrider/web":
        lines.append("`DragonRiderServlet.java` is the web console servlet; `DragonRiderDispatcherServlet.java` extends it.")
    if rel.as_posix() == "dragon-rider-core":
        lines.append("Toggle storage: `src/main/java/org/dragonrider/store/`; strategies: `src/main/java/org/dragonrider/strategy/`.")
        lines.append("SQL table definitions: `src/main/resources/schema-ddl.sql` (DB2 variant: `schema-ddl-db2.sql`).")
    if rel.as_posix() == "dragon-rider-core/src/main/java/org/dragonrider/store":
        lines.append("`JdbcQueryBuilder.java` constructs CREATE TABLE statements; packaged SQL is in `src/main/resources/schema-ddl.sql` relative to core.")
    if rel.as_posix() == "dragon-rider-web/src/main/resources":
        lines.append("Console CSS: `static/css/`; embedded stylesheet: `dragon-rider-embedded.css`.")
    if rel.as_posix() == "dragon-rider-core/src/main/resources":
        lines.append("`schema-ddl.sql` defines DRAGONRIDER_FEATURES, ROLES, CUSTOM_PROPERTIES, PROPERTIES, and AUDIT tables.")
    return "\n".join(lines) + "\n"


def main() -> None:
    directories = sorted((p for p in ROOT.rglob("*") if p.is_dir()), key=str)
    directories.insert(0, ROOT)
    for directory in directories:
        target = directory / "AGENTS.md"
        if target.exists():
            raise RuntimeError(f"Refusing to overwrite existing guide: {target}")
        target.write_text(guide(directory), encoding="utf-8")
    missing = [p for p in directories if not (p / "AGENTS.md").is_file()]
    print(f"directories={len(directories)} guides={len(directories) - len(missing)} missing={len(missing)}")


if __name__ == "__main__":
    main()
