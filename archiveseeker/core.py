import bz2, gzip, lzma, os, time
CODECS={
 "gzip":(lambda d,l:gzip.compress(d,compresslevel=l),gzip.decompress,[1,6,9]),
 "bz2":(lambda d,l:bz2.compress(d,compresslevel=l),bz2.decompress,[1,5,9]),
 "lzma":(lambda d,l:lzma.compress(d,preset=l),lzma.decompress,[0,6,9]),
}
def read_input(path):
    if os.path.isdir(path):
        chunks=[]
        for dp,_,files in os.walk(path):
            for f in sorted(files):
                chunks.append(open(os.path.join(dp,f),"rb").read())
        return b"".join(chunks)
    return open(path,"rb").read()
def benchmark(data, codecs=None):
    rows=[]
    for name,(comp,decomp,levels) in (codecs or CODECS).items():
        for level in levels:
            t0=time.perf_counter(); packed=comp(data,level); t1=time.perf_counter()
            back=decomp(packed); t2=time.perf_counter()
            assert back==data, f"{name} roundtrip failed"
            rows.append({"codec":name,"level":level,"original":len(data),"compressed":len(packed),
                "ratio":round(len(packed)/max(1,len(data)),4),
                "compress_s":round(t1-t0,4),"decompress_s":round(t2-t1,4)})
    return rows
def recommend(rows, mode="archive"):
    if mode=="fast":
        return min(rows,key=lambda r:r["compress_s"]+r["decompress_s"])
    if mode=="balanced":
        return min(rows,key=lambda r:r["compressed"]*(1+r["compress_s"]))
    return min(rows,key=lambda r:r["compressed"])
