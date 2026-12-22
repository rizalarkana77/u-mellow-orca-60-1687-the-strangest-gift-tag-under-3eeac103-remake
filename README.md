# The Strangest Gift Tag Under the Christmas Tree

![make.fun badge](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/rizalarkana77/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103-remake/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/rizalarkana77/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103-remake/reward.svg)

Remake entry for the make.fun competition
[The Strangest Gift Tag Under the Christmas Tree](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103).

One tag, 117 of 120 characters. The tag is the letter; the
scarf under the tree is only its envelope:

> To Mom, in Dad's best handwriting: he practiced 'I love you' 40 times for this tag. The scarf is merely the envelope.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) composes the tag
from its three beats, checks it against the gate (single line,
1 to 120 characters), writes `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`) atomically, and reads it back to
verify. Deterministic: identical bytes on every run.

## License

MIT -- see [LICENSE](LICENSE).
