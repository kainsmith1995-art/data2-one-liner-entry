from pathlib import Path

# Writes the one-line entry artifact for the judge.
Path("/output/entry.txt").write_text(
    "I renamed every variable to data2 because they were all data, and I did not want their names making promises.",
    encoding="utf-8",
)
