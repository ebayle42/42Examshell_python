import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib"))
from ctester import CTester, rand_str  # noqa: E402

t = CTester(__file__)
r = random.Random(42)


def S(alphabet, lo, hi):
    return rand_str(r, alphabet, lo, hi)


cases = [[], ['-abc', '-ijk'], ['-z'], ['-abc', '-hijk'], ['-%']]
# -h together with an invalid option is never tested: the subject does not say which one wins
LETTERS = "abcdefgijklmnopqrstuvwxyz"  # no 'h'
cases += [["-a"], ["-z"], ["-abcdefgijklmnopqrstuvwxyz"], ["-h"], ["-ah"], ["-a", "-h"], ["-aaa", "-a"],
          ["-A"], ["-1"], ["-a", "-b-"], ["-y", "-z"], ["-abc", "-ijk", "-xyz"]]
for _ in range(150):
    args = ["-" + S(LETTERS, 1, 6) for _ in range(r.randint(1, 5))]
    x = r.random()
    if x < 0.2:
        i = r.randrange(len(args))
        args[i] = args[i] + "h" + S(LETTERS, 0, 3)
    elif x < 0.4:
        i = r.randrange(len(args))
        pos = r.randint(1, len(args[i]))
        args[i] = args[i][:pos] + r.choice("ABZ09%_=") + args[i][pos:]
    cases.append(args)
t.cases(cases).done()
