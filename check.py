#!/usr/bin/env python3
"""check.py pack.json [last-signed-pack.json]: the checks made before a pack is signed."""
import json
import sys

MAX_BYTES = 256 * 1024
MAX_NUMBER = 10 ** 9
KEYS = ("format", "pack", "minSeven", "maxSeven", "notes", "texts", "theme", "features", "actions", "layouts")


def stop(message):
    print("::error::pack.json: " + message)
    sys.exit(1)


def unique(pairs):
    out = {}
    for name, value in pairs:
        if name in out:
            stop("%a appears twice in the same block. Delete one of them." % name)
        out[name] = value
    return out


def constant(word):
    stop("%s is not allowed. Use an ordinary number." % word)


def load(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique, parse_constant=constant)


def main():
    with open(sys.argv[1], "rb") as f:
        data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        stop("the file is over 256 KB. Make it smaller.")
    try:
        pack = load(data)
    except UnicodeDecodeError:
        stop("the file is not plain UTF-8 text.")
    except json.JSONDecodeError as e:
        stop("broken JSON at line %d, column %d (%s). Look there and just before for a missing or extra "
             "comma, quote or bracket." % (e.lineno, e.colno, e.msg))
    except (ValueError, RecursionError):
        stop("broken JSON: a number is far too long or blocks are nested too deeply.")
    if not isinstance(pack, dict):
        stop("the whole file must be one block in { }.")
    for name in pack:
        if name not in KEYS:
            stop("%a is not a known entry. Check the spelling. Known: %s." % (name, ", ".join(KEYS)))
    if type(pack.get("format")) is not int or pack["format"] != 1:
        stop('"format" must be 1.')
    number = pack.get("pack")
    if type(number) is not int or not 1 <= number <= MAX_NUMBER:
        stop('"pack" must be a whole number, 1 or more, without quotes.')
    for name in ("minSeven", "maxSeven"):
        if not isinstance(pack.get(name), str) or not pack[name]:
            stop('"%s" is missing. It is a version in quotes, such as "1.0".' % name)

    if len(sys.argv) > 2:
        try:
            with open(sys.argv[2], "rb") as f:
                last = json.loads(f.read().decode("utf-8"))["pack"]
            last = int(last)
        except (ValueError, KeyError, TypeError, OverflowError, RecursionError):
            print("::warning::The last signed pack has no readable number, so the number was not compared.")
        else:
            if number <= last:
                stop('"pack" is %d, but pack %d was already signed. Change it to %d or higher.'
                     % (number, last, last + 1))
    print("pack %d passed the checks" % number)


if __name__ == "__main__":
    main()
