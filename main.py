"""First-to-Pass Even-Square Sum.

Reads one line of space-separated integers (1 to 500,000 of them, each up
to 1,000 digits, negatives and zero included) and writes the sum of the
squares of the even integers only, as a decimal integer followed by a
line feed.  Odd integers contribute nothing; with no even integer the
answer is 0.

Exact big-integer arithmetic throughout: values far beyond 64 bits are
squared and summed with Python's arbitrary-precision integers, never
with floats.  Parity is read from each token's last digit byte, so odd
integers -- however huge -- are skipped without ever being parsed.
"""

# Byte values of the even decimal digits '0', '2', '4', '6', '8'.
_EVEN_LAST_BYTES = frozenset((48, 50, 52, 54, 56))


def solve(data):
    """Return the sum of squares of the even integers in ``data``.

    ``data`` is the raw input bytes: integers separated by whitespace,
    each an optional minus sign followed by digits.  Splitting on any
    whitespace accepts a missing final line feed and tolerates stray
    blank space; empty input yields 0.
    """
    total = 0
    for token in data.split():
        # The last byte is the units digit; its parity is the number's
        # parity, sign included (e.g. -2 ends in '2', -3 ends in '3').
        if token[-1] in _EVEN_LAST_BYTES:
            value = int(token)
            total += value * value
    return total


def main():
    """File IO for the grader.

    The single test case sits in the input directory as ``<id>.in`` and
    the answer belongs in the output directory as ``<id>.out`` with the
    same id.  The directories come from MAKEFUN_INPUT_DIR /
    MAKEFUN_OUTPUT_DIR when set (the local grader hands them over that
    way) and fall back to /input and /output, where the server mounts
    them.  Standard input is closed and standard output is not read.
    """
    import os

    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    case_id = None
    for name in os.listdir(input_dir):
        if name.endswith(".in"):
            case_id = name[:-3]
            break
    if case_id is None:
        # No case file: still leave a well-formed answer behind.
        case_id = "answer"
        data = b""
    else:
        with open(os.path.join(input_dir, case_id + ".in"), "rb") as handle:
            data = handle.read()

    answer = str(solve(data)).encode("ascii") + b"\n"

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + ".out"), "wb") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
