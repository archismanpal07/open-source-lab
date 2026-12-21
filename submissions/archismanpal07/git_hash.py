"""Task 2: How Git Names Your Files.

Copy this file to submissions/<your-username>/git_hash.py and fill in the two
functions. Read tasks/02-how-git-names-files.md before you start.

Try it:    python3 submissions/<your-username>/git_hash.py hello.txt
Compare:   git hash-object hello.txt
Test it:   python3 tools/check.py <your-username>
"""
import hashlib  # noqa: F401  (you will need it)
import sys


def blob_hash(content: bytes) -> str:
    """Return the 40-character id that Git gives a file holding these bytes.

    It must print the same thing as `git hash-object <file>`.
    """
    size = len(content)
    header = f"blob {size}\0".encode("utf-8")
    store = header + content
    return hashlib.sha1(store).hexdigest()


def tree_hash(files: dict) -> str:
    """Return the id that Git gives a folder holding these files.

    `files` maps each file name to its bytes, for example
        {"hello.txt": b"hello\\n", "empty.txt": b""}
    Every file is a normal file (Git calls its mode 100644), and there are no
    sub-folders. It must match what `git write-tree` prints after `git add`
    of the same files.
    """
    entries = []
    for name, content in sorted(files.items()):
        mode = "100644"
        sha1 = blob_hash(content)
        entry = f"{mode} {name}\0".encode("utf-8") + bytes.fromhex(sha1)
        entries.append(entry)
    tree_content = b"".join(entries)
    size = len(tree_content)
    header = f"tree {size}\0".encode("utf-8")
    store = header + tree_content
    return hashlib.sha1(store).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 git_hash.py FILE [FILE ...]")
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            print(blob_hash(f.read()), path)
