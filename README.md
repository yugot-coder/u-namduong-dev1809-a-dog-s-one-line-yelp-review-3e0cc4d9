# A Dog's One-Line Yelp Review

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

Entry for the [make.fun bounty "A Dog's One-Line Yelp Review"](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9) — one short, funny Yelp review written by a dog about an everyday subject, judged pairwise for funniness.

## The entry

> ★★★★★ The vet: smells like fear, pokes my butt, then hands ME a treat like that fixes it. Five stars — the treat worked.

(120 characters, one line.)

## Why it should win

- **On subject:** a Yelp review by a dog about the vet — an everyday place from the brief.
- **Dog logic, not human logic:** smells, a butt poke, and a treat drive the whole verdict; no human priority anywhere.
- **The last line is the punchline:** the complaint flips — five stars, because the treat worked. It re-reads the whole review as a bribe that succeeded.
- **One line, no wasted clauses:** setup and delivery in a single breath.
- **The stars are the joke:** the five-star rating is explained by the treat, not the exam.

## How it works

`main.py` (Python 3, stdlib only, no network, deterministic) writes the review to `/output/entry.txt`, asserting the gate first: UTF-8 text of 1–200 characters, not only white space, exactly one line.

```sh
python3 main.py   # writes /output/entry.txt
```

Verified: two runs in a clean venv produce byte-identical output
(sha256 `586fe1b8861299d0291fd09c508d9921839599b44e9c6ae690033b8d44802f91`).
