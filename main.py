"""OneLineDuplicateFinder: write the one-line Python entry to entry.txt.

The entry is a complete duplicate-file finder in a single line of Python.
It walks a folder (the current folder, or one named on the command line),
hashes every non-empty file with SHA-256, groups files with identical
content, and prints each duplicate group with the disk space it wastes,
largest waste first. Standard library only; requires Python 3.11 or newer
for hashlib.file_digest.
"""

import os

ENTRY = r"""import os,sys,hashlib,collections;g=os.path.getsize;h=collections.defaultdict(list);[h[hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()].append(p)for r,_,fs in os.walk(next(iter(sys.argv[1:]),'.'))for f in fs if os.path.isfile(p:=os.path.join(r,f))and g(p)];[print(f'{len(v)} copies, {(len(v)-1)*g(v[0])/1e6:.1f} MB wasted:',*v,sep='\n  ')for v in sorted((v for v in h.values()if len(v)>1),key=lambda v:-(len(v)-1)*g(v[0]))]"""


def main() -> None:
    """Write the one-liner to entry.txt in the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)}-character one-liner to {entry_path}")


if __name__ == "__main__":
    main()
