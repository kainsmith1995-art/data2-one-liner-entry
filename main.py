from pathlib import Path

Path("/output/entry.txt").write_text(
    "I renamed every variable to data2 because autocomplete kept making distinctions I had not approved.",
    encoding="utf-8",
)
