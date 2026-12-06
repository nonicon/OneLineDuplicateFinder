# OneLineDuplicateFinder

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nonicon/OneLineDuplicateFinder/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nonicon/OneLineDuplicateFinder/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

A complete duplicate-file finder in a single line of Python, entered in
make.fun's "Best One Line of Python" bounty.

## The one-liner

```python
import os,sys,hashlib,collections;g=os.path.getsize;h=collections.defaultdict(list);[h[hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()].append(p)for r,_,fs in os.walk(next(iter(sys.argv[1:]),'.'))for f in fs if os.path.isfile(p:=os.path.join(r,f))and g(p)];[print(f'{len(v)} copies, {(len(v)-1)*g(v[0])/1e6:.1f} MB wasted:',*v,sep='\n  ')for v in sorted((v for v in h.values()if len(v)>1),key=lambda v:-(len(v)-1)*g(v[0]))]
```

## What it does

Run it in any folder, or pass a folder as the first argument:

```sh
python3 -c "<the one-liner above>" ~/Downloads
```

It walks the folder tree, hashes every non-empty file with SHA-256
(`hashlib.file_digest`, standard library, Python 3.11+), and groups files
whose contents are byte-for-byte identical — so renamed copies are caught,
while files that merely share a name or size are not falsely flagged. Each
duplicate group is printed with how many copies exist and how many megabytes
the extra copies waste, sorted so the biggest waste comes first:

```text
2 copies, 3.0 MB wasted:
  /home/you/Downloads/report (1).pdf
  /home/you/Downloads/report.pdf
```

No dependencies, no configuration, and it only reads: nothing is deleted,
so you decide what to remove.

## How this entry is packaged

`main.py` is the entrypoint the make.fun program harness runs. It writes
the one-liner above, exactly as shown, to `entry.txt` in the output
directory (`OUTPUT_DIR`, defaulting to `/output`), where the bounty gate
checks it is 1 to 500 characters of UTF-8 text and the judge compares it
against the other one-liners.

## License

MIT. See `LICENSE`.
