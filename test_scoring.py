"""
Checks your score_guess() function against the tricky cases.

Put this file next to wordle.py, then run:

    uv run test_scoring.py

It expects wordle.py to contain a function like:

    def score_guess(guess, answer):
        ...returns a 5-character string of G / Y / -

Don't edit this file. Edit wordle.py until all the tests pass.
"""

try:
    from wordle import score_guess
except ImportError:
    raise SystemExit(
        "Couldn't find score_guess() in wordle.py.\n"
        "Check the file is named wordle.py, is in this same folder,\n"
        "and defines a function called score_guess."
    )

# (guess, answer, expected result)
CASES = [
    ("CRANE", "CRANE", "GGGGG", "every letter in the right place"),
    ("SPOIL", "CRANE", "-----", "nothing in common"),
    ("CRUEL", "CRANE", "GG-Y-", "a mix of all three marks"),
    ("BOBBY", "ABBEY", "Y-G-G", "three B's, but the answer only has two"),
    ("ERASE", "SPEED", "Y--YY", "two E's in the guess, two in the answer"),
    ("EEEEE", "SPEED", "--GG-", "greens are claimed before yellows"),
    ("LEVEL", "LOWLY", "G---Y", "second L is yellow, the E's are not there"),
    ("SPEED", "ERASE", "Y-YY-", "the same pair, the other way round"),
]

passed = 0
failed = []

for guess, answer, expected, note in CASES:
    try:
        actual = score_guess(guess, answer)
    except Exception as e:
        failed.append((guess, answer, expected, f"crashed: {e}", note))
        continue
    if actual == expected:
        passed += 1
        print(f"  pass   {guess} vs {answer}  ->  {actual}")
    else:
        failed.append((guess, answer, expected, actual, note))

print()
for guess, answer, expected, actual, note in failed:
    print(f"  FAIL   {guess} vs {answer}")
    print(f"         expected {expected}, got {actual}")
    print(f"         this case is about: {note}")
    print()

print(f"{passed}/{len(CASES)} passed")

if failed:
    print("\nKeep going. The duplicate-letter cases are the hard ones —")
    print("if those are the only failures, re-read the two-pass rule.")
else:
    print("\nAll green. Your scoring engine is correct — that was the hard part.")
