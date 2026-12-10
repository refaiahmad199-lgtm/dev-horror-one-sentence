import os

TEXT = """At 3:04 a.m. the deploy succeeded, the tests passed, and then production quietly emailed every customer a password reset link generated from the staging database I had copied that afternoon."""


def save() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    save()
