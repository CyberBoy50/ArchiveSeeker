import argparse, json, sys
from .core import read_input, benchmark, recommend
def main(argv=None):
    p=argparse.ArgumentParser(prog="archiveseeker",description="Benchmark gzip/bz2/lzma levels on a file or folder and recommend one for compress-once archives.")
    p.add_argument("path"); p.add_argument("--mode",choices=["archive","balanced","fast"],default="archive")
    p.add_argument("--json",action="store_true")
    args=p.parse_args(argv)
    data=read_input(args.path); rows=benchmark(data); best=recommend(rows,args.mode)
    if args.json:
        print(json.dumps({"rows":rows,"recommendation":best},indent=2)); return 0
    print(f"Input: {len(data)} bytes")
    print(f"{'codec':6} {'lvl':>3} {'size':>10} {'ratio':>7} {'comp s':>8} {'decomp s':>9}")
    for r in rows:
        print(f"{r['codec']:6} {r['level']:>3} {r['compressed']:>10} {r['ratio']:>7} {r['compress_s']:>8} {r['decompress_s']:>9}")
    print(f"\nRecommendation ({args.mode}): {best['codec']} level {best['level']} -> {best['compressed']} bytes")
    return 0
if __name__=="__main__":
    sys.exit(main())
