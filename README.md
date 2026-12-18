# ArchiveSeeker

Which compression level should you use for a compress-once archive - a tool
release, a backup, a dataset? ArchiveSeeker benchmarks Python's built-in
gzip, bz2 and lzma at several levels on your actual file or folder, reports
size vs compress/decompress time, verifies every roundtrip, and recommends
a codec+level for archive, balanced or fast mode. Pure standard library,
runs on Windows and Kali, no x86/SIMD dependency.

Inspired by FedNazar/KittenRed (16 stars, BSD-2-Clause), a C99 LZSS codec
with zlib-beating ratios and LZ4-like decode speed. ArchiveSeeker is
original code and takes the practical slice: choosing the best level for
your data with the codecs already on your machine.

## Quick start

Step 1 - clone and enter:
```bash
git clone https://github.com/CyberBoy50/ArchiveSeeker.git
cd ArchiveSeeker
```
Expected: an `ArchiveSeeker` folder with `archiveseeker/`, `examples/`, `tests/`.

Step 2 - benchmark the example:
```bash
python3 -m archiveseeker examples/sample.txt
```
Expected: a table of 9 codec/level rows and a recommendation line.

Step 3 - benchmark your own folder, fast mode:
```bash
python3 -m archiveseeker /path/to/folder --mode fast
```
Expected: same table, recommendation favors speed over size.

Step 4 - JSON output:
```bash
python3 -m archiveseeker examples/sample.txt --json
```
Expected: rows + recommendation as JSON.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
Expected: all tests pass.

## License

MIT - see LICENSE. Upstream inspiration credited above; no upstream code copied.
