import check50
import check50.c

# The array in the starter code:
# {42, 17, 8, 93, 17, 56, 4, 71, 17, 30, 88, 61}


@check50.check()
def exists():
    """linear.c exists"""
    check50.exists("linear.c")


@check50.check(exists)
def compiles():
    """linear.c compiles"""
    check50.c.compile("linear.c", lcs50=True)


@check50.check(compiles)
def first_match():
    """finds the first of several matches (17 -> index 1)"""
    check50.run("./linear").stdin("17").stdout("Found at index 1\n", "Found at index 1\n").exit(0)


@check50.check(compiles)
def first_element():
    """finds a target at the start of the array (42 -> index 0)"""
    check50.run("./linear").stdin("42").stdout("Found at index 0\n", "Found at index 0\n").exit(0)


@check50.check(compiles)
def last_element():
    """finds a target at the end of the array (61 -> index 11)"""
    check50.run("./linear").stdin("61").stdout("Found at index 11\n", "Found at index 11\n").exit(0)


@check50.check(compiles)
def not_found():
    """prints Not found for a missing target (5)"""
    check50.run("./linear").stdin("5").stdout("Not found\n", "Not found\n").exit(0)


@check50.check(first_match)
def count_many():
    """counts every match (17 -> Count: 3)"""
    check50.run("./linear").stdin("17").stdout("Count: 3\n", "Count: 3\n").exit(0)


@check50.check(first_match)
def indexes_many():
    """lists every index of a match (17 -> Indexes: 1 4 8)"""
    check50.run("./linear").stdin("17").stdout("Indexes: 1 4 8 ?\n", "Indexes: 1 4 8\n").exit(0)


@check50.check(last_element)
def count_one():
    """counts and lists a single match (61 -> Count: 1, Indexes: 11)"""
    check50.run("./linear").stdin("61") \
        .stdout("Count: 1\n", "Count: 1\n") \
        .stdout("Indexes: 11 ?\n", "Indexes: 11\n").exit(0)
  
@check50.check(not_found)
def count_zero():
    """prints Count: 0 and no Indexes line for a missing target (5)"""
    out = check50.run("./linear").stdin("5").stdout()
    if "Count: 0" not in out:
        raise check50.Mismatch("Count: 0\n", out)
    if "Indexes" in out:
        raise check50.Failure("Indexes line should not be printed when the count is 0")
