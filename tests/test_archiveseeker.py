import unittest
from archiveseeker.core import benchmark, recommend
class T(unittest.TestCase):
    def test_rows(self):
        rows=benchmark(b"hello world "*100)
        self.assertEqual(len(rows),9)
    def test_ratio(self):
        rows=benchmark(b"a"*10000)
        self.assertTrue(all(r["ratio"]<0.1 for r in rows))
    def test_recommend_archive_smallest(self):
        rows=benchmark(b"hello world "*100)
        self.assertEqual(recommend(rows)["compressed"],min(r["compressed"] for r in rows))
    def test_recommend_fast(self):
        rows=[{"codec":"x","level":1,"compressed":100,"compress_s":1,"decompress_s":1},
              {"codec":"y","level":9,"compressed":50,"compress_s":9,"decompress_s":9}]
        self.assertEqual(recommend(rows,"fast")["codec"],"x")
        self.assertEqual(recommend(rows,"archive")["codec"],"y")
if __name__=="__main__": unittest.main()
