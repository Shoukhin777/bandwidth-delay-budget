# Created and owned by Shoukhin.
import unittest
from tool import analyze
def p(i,rate,rtt,w):return dict(id=i,rate_bps=rate,rtt_us=rtt,window_bytes=w)
class Tests(unittest.TestCase):
    def test_window_limited(self):
        x=analyze({"paths":[p("a",500000000,8000,250000)]})["paths"][0]
        self.assertEqual(x["bdp_bytes"],500000)
        self.assertEqual(x["modeled_rate_bps"],250000000)
        self.assertEqual(x["window_shortfall_bytes"],250000)
    def test_capacity(self):
        x=analyze({"paths":[p("a",500000000,8000,800000)]})["paths"][0]
        self.assertEqual(x["modeled_rate_bps"],500000000)
        self.assertEqual(x["window_shortfall_bytes"],0)
    def test_rounding(self):
        x=analyze({"paths":[p("a",1,1,0)]})["paths"][0]
        self.assertEqual(x["bdp_bytes"],1)
        self.assertEqual(x["modeled_rate_bps"],0)
    def test_aggregate(self):
        x=analyze({"paths":[p("b",8000000,1000000,2000000),p("a",8000000,1000000,500000)],"buffer_multiplier":2})
        self.assertEqual(x["total_modeled_rate_bps"],12000000)
        self.assertEqual(x["total_buffer_budget_bytes"],4000000)
        self.assertEqual([r["id"] for r in x["paths"]],["a","b"])
    def test_zero(self):
        self.assertEqual(analyze({"paths":[p("a",0,1,0)]})["total_modeled_rate_bps"],0)
        self.assertEqual(analyze({"paths":[]})["total_buffer_budget_bytes"],0)
    def test_large_exact(self):
        n=10**18
        x=analyze({"paths":[p("a",n,n,n)]})["paths"][0]
        self.assertEqual(x["bdp_bytes"],n*n//8000000)
    def test_invalid(self):
        for item in (p("a",True,1,1),p("a",1,0,1),p("a",1,1,-1),p("",1,1,1)):
            with self.assertRaises(ValueError):analyze({"paths":[item]})
        with self.assertRaises(ValueError):analyze({"paths":[p("a",1,1,1)]*2})
        with self.assertRaises(ValueError):analyze({"paths":[],"buffer_multiplier":0})
    def test_invariants(self):
        for rate in (0,1,8000000,100000001):
            for rtt in (1,10,1000):
                x=analyze({"paths":[p("a",rate,rtt,0)]})["paths"][0]
                y=analyze({"paths":[p("a",rate,rtt,x["bdp_bytes"])]})["paths"][0]
                self.assertEqual(y["modeled_rate_bps"],rate)
                self.assertEqual(y["window_shortfall_bytes"],0)
