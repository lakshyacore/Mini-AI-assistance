from pathlib import Path

# Only allow searches inside the project's workspace folder
WORKSPACE_DIR = Path(__file__).resolve().parent.parent / "workspace"

def search_files(query):
    """Search for text inside files in the workspace folder."""

    if not isinstance(query, str):
        return "Error: Search query must be text."

    query = query.strip()

    if not query:
        return "Please provide something to search for."

    if len(query) > 200:
        return "Error: Search query is too long."

    if not WORKSPACE_DIR.exists():
        return "Workspace folder does not exist."

    results = []

    try:
        for file_path in WORKSPACE_DIR.rglob("*"):
            if not file_path.is_file():
                continue

            # Only search text files
            if file_path.suffix.lower() not in {
                ".txt", ".md", ".py", ".html", ".css", ".js", ".json", ".csv"
            }:
                continue

            try:
                content = file_path.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

                for line_number, line in enumerate(
                    content.splitlines(), start=1
                ):
                    if query.lower() in line.lower():
                        relative_path = file_path.relative_to(WORKSPACE_DIR)

                        results.append(
                            f"{relative_path} (line {line_number}): {line.strip()}"
                        )

                        if len(results) >= 20:
                            return "\n".join(results)

            except (OSError, UnicodeError):
                continue

        if not results:
            return f"No results found for '{query}'."

        return "\n".join(results)

    except OSError:
        return "Error: Could not search workspace files."
