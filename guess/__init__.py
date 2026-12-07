import check50
import check50.c


def play(*answers):
    return check50.run("./guess").stdin("\n".join(answers), prompt=False)


@check50.check()
def exists():
    """guess.c exists"""
    check50.exists("guess.c")


@check50.check(exists)
def compiles():
    """guess.c compiles"""
    check50.c.compile("guess.c", lcs50=True)


@check50.check(compiles)
def first_guess():
    """guesses 50 first and wins right away when told c"""
    play("c").stdout("My guess: 50\n", "My guess: 50\n") \
        .stdout("Got it in 1 guesses?!\n", "Got it in 1 guess!\n").exit(0)


@check50.check(compiles)
def sample_game():
    """finds 37 in 3 guesses (50, 25, 37)"""
    play("l", "h", "c") \
        .stdout("My guess: 50\n", "My guess: 50\n") \
        .stdout("My guess: 25\n", "My guess: 25\n") \
        .stdout("My guess: 37\n", "My guess: 37\n") \
        .stdout("Got it in 3 guesses!\n", "Got it in 3 guesses!\n").exit(0)


@check50.check(compiles)
def finds_100():
    """finds 100 in 7 guesses"""
    p = play("h", "h", "h", "h", "h", "h", "c")
    for g in [50, 75, 88, 94, 97, 99, 100]:
        p.stdout(f"My guess: {g}\n", f"My guess: {g}\n")
    p.stdout("Got it in 7 guesses!\n", "Got it in 7 guesses!\n").exit(0)


@check50.check(compiles)
def finds_1():
    """finds 1 in 6 guesses"""
    p = play("l", "l", "l", "l", "l", "c")
    for g in [50, 25, 12, 6, 3, 1]:
        p.stdout(f"My guess: {g}\n", f"My guess: {g}\n")
    p.stdout("Got it in 6 guesses!\n", "Got it in 6 guesses!\n").exit(0)
  
@check50.check(compiles)
def changed_number():
    """catches a user who changed their number"""
    play("h", "h", "h", "h", "h", "h", "h", "h") \
        .stdout("You changed your number!\n", "You changed your number!\n")
