import check50
import check50.c

SAMPLE = ["8", "3", "9", "14", "21", "27", "33", "40", "46"]   # size, then 8 sorted numbers


def run_with(numbers, target=None):
    """Start ./binary, type the size and the numbers, then the target if given."""
    inputs = [str(len(numbers))] + [str(n) for n in numbers]
    if target is not None:
        inputs.append(str(target))
    return check50.run("./binary").stdin("\n".join(inputs), prompt=False)


def lines(*expected):
    """Build a regex and a readable version for several lines in a row."""
    return "\n".join(expected) + "\n", "\n".join(expected) + "\n"


NUMS = [3, 9, 14, 21, 27, 33, 40, 46]


@check50.check()
def exists():
    """binary.c exists"""
    check50.exists("binary.c")


@check50.check(exists)
def compiles():
    """binary.c compiles"""
    check50.c.compile("binary.c", lcs50=True)


# ---------- Task 3: sorted check ----------

@check50.check(compiles)
def not_sorted():
    """rejects an unsorted list with Not sorted and exit code 1"""
    run_with([5, 12, 7, 20]).stdout("Not sorted\n", "Not sorted\n").exit(1)


@check50.check(compiles)
def not_sorted_end():
    """rejects a list that is only out of order at the very end"""
    run_with([1, 2, 3, 4, 0]).stdout("Not sorted\n", "Not sorted\n").exit(1)


@check50.check(compiles)
def sorted_with_repeats():
    """accepts a sorted list with repeated values (2 2 5 5 9)"""
    out = run_with([2, 2, 5, 5, 9], 9).stdout()
    if "Not sorted" in out:
        raise check50.Failure("2 2 5 5 9 is sorted, but the program printed Not sorted")
    if "Found at index 4" not in out:
        raise check50.Mismatch("Found at index 4\n", out,
                               help="the list is sorted, so the program should go on and search for 9")

  # ---------- Task 4: binary search with a trace ----------

@check50.check(compiles)
def trace_found():
    """finds 40 with the correct trace (indexes 3, 5, 6)"""
    run_with(NUMS, 40).stdout(*lines(
        "Checking index 3: 21",
        "Checking index 5: 33",
        "Checking index 6: 40",
        "Found at index 6")).exit(0)


@check50.check(compiles)
def trace_not_found():
    """reports Not found for 10 with the correct trace (indexes 3, 1, 2)"""
    run_with(NUMS, 10).stdout(*lines(
        "Checking index 3: 21",
        "Checking index 1: 9",
        "Checking index 2: 14",
        "Not found")).exit(0)


@check50.check(compiles)
def found_middle():
    """finds the middle element on the first check (21 -> index 3)"""
    run_with(NUMS, 21).stdout(*lines(
        "Checking index 3: 21",
        "Found at index 3")).exit(0)


@check50.check(compiles)
def found_first():
    """finds the first element (3 -> index 0)"""
    run_with(NUMS, 3).stdout(*lines(
        "Checking index 3: 21",
        "Checking index 1: 9",
        "Checking index 0: 3",
        "Found at index 0")).exit(0)


@check50.check(compiles)
def found_last():
    """finds the last element (46 -> index 7)"""
    run_with(NUMS, 46).stdout(*lines(
        "Checking index 3: 21",
        "Checking index 5: 33",
        "Checking index 6: 40",
        "Checking index 7: 46",
        "Found at index 7")).exit(0)


@check50.check(compiles)
def too_big():
    """reports Not found for a target bigger than every number (50)"""
    run_with(NUMS, 50).stdout(*lines(
        "Checking index 7: 46",
        "Not found")).exit(0)

@check50.check(compiles)
def size_one():
    """works on a list of one number"""
    run_with([8], 8).stdout(*lines(
        "Checking index 0: 8",
        "Found at index 0")).exit(0)


# ---------- Task 5: counting comparisons ----------

@check50.check(trace_found)
def counts_found():
    """counts comparisons for 40 (Linear 7, Binary 3)"""
    run_with(NUMS, 40).stdout(*lines(
        "Linear comparisons: 7",
        "Binary comparisons: 3")).exit(0)


@check50.check(trace_not_found)
def counts_not_found():
    """counts comparisons for a missing target 10 (Linear 8, Binary 3)"""
    run_with(NUMS, 10).stdout(*lines(
        "Linear comparisons: 8",
        "Binary comparisons: 3")).exit(0)


@check50.check(found_first)
def counts_first():
    """counts comparisons for 3 (Linear 1, Binary 3)"""
    run_with(NUMS, 3).stdout(*lines(
        "Linear comparisons: 1",
        "Binary comparisons: 3")).exit(0)


@check50.check(found_last)
def counts_last():
    """counts comparisons for 46 (Linear 8, Binary 4)"""
    run_with(NUMS, 46).stdout(*lines(
        "Linear comparisons: 8",
        "Binary comparisons: 4")).exit(0)
