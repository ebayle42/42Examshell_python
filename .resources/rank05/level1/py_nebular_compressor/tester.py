import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib"))
from pytester import Tester  # noqa: E402

t = Tester(__file__, "py_nebular_compressor.py")
r = t.rng


def runs():
    # run lengths 10 and 19 are left out: the subject does not say if "a9a" or "a9a1" is expected
    s = ""
    for _ in range(r.randint(0, 6)):
        s += r.choice("abcXY!") * r.choice([1, 1, 2, 3, 5, 8, 9, 11, 13, 18, 20, 27])
    return s


cases = [("compress", "abc"), ("compress", "aabcccccaaa"), ("compress", "aaaaaaaaaaaaa"),
         ("decompress", "a2bc5a3"), ("decompress", "a9a4"), ("compress", ""), ("decompress", ""),
         ("invalid", "abc"), ("Compress", "abc"), ("", "abc"), ("compress", "a"), ("compress", "a" * 9),
         ("compress", "a" * 18), ("decompress", "a9a9"), ("decompress", "x")]
plain = [runs() for _ in range(250)]
cases += [("compress", p) for p in plain]
cases += [("decompress", t.ref.py_nebular_compressor("compress", p)) for p in plain]
cases += [(r.choice(["zip", "COMPRESS", "decompress ", "unzip"]), "abc") for _ in range(10)]
t.func("py_nebular_compressor", cases).done()
