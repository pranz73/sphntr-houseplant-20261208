# sphntr-houseplant-20261208

[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/pranz73/sphntr-houseplant-20261208/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/pranz73/sphntr-houseplant-20261208/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A one-line performance review of you, written by your houseplant.

The comedy is in the format: cold HR language — a formal review
header, an "exceeds expectations" rating, feedback formally
submitted — coming from a creature that can only sit still and
wilt. The review is honest about the three things a plant actually
experiences: watering that arrives in panic floods after droughts,
light that depends on whether the curtains were remembered, and
neglect rated above expectations. The plant's only available
feedback channel is dropping leaves, so that is how it files its
response.

The final line is 159 characters:

> Performance review: watering in panic floods after droughts, light subject to curtains, neglect exceeds expectations. Feedback submitted: three dropped leaves.

Five candidate lines in different plant voices were drafted and
scored in judging order — plant voice, comic timing, originality,
word economy — and the winner was partially revised: a
spite-based ending was replaced with the dropped-leaves feedback
so the reveal lands on the final words. The full candidate notes
live in the `main.py` docstring.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library, creates
`/output` if needed, and deterministically writes the single line
(at most 199 characters) to `/output/entry.txt`.
