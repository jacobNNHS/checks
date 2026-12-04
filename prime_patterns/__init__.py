 import re

import check50
import check50.c

# The eight five-digit numbers of the form AB0AB that are a product of
# exactly 5 distinct odd primes.
# Every AB0AB = AB * 1001 = AB * 7 * 11 * 13, so AB must be the product of
# two more distinct odd primes (other than 7, 11, 13).
ANSWERS = [15015, 51051, 57057, 69069, 85085, 87087, 93093, 95095]


@check50.check()
def exists():
    """prime_patterns.c exists"""
    check50.exists("prime_patterns.c")


@check50.check(exists)
def compiles():
    """prime_patterns.c compiles"""
    check50.c.compile("prime_patterns.c", lcs50=True)


@check50.check(compiles)
def no_hardcoding():
    """prime_patterns.c computes the answers instead of hard-coding them"""
    source = open("prime_patterns.c").read()
    if any(str(n) in source for n in ANSWERS):
        raise check50.Failure(
            "your code should find the numbers with loops, not type them in"
        )


@check50.check(compiles)
def correct_output():
    """prints the correct numbers, one per line, in increasing order"""
    output = check50.run("./prime_patterns").stdout(timeout=10)
    lines = [line.strip() for line in output.strip().splitlines()]
    if lines != [str(n) for n in ANSWERS]:
        raise check50.Failure(
            "your output is not correct",
            help="Check each condition: hundreds digit 0, ten-thousands = tens, "
                 "thousands = ones, and exactly 5 distinct odd prime factors. "
                 "Print only the numbers, one per line, smallest to largest.",
        )
