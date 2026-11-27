# One Word for Your Wi-Fi

[![make.fun](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![Rank](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/ukyo9k/one-word-for-your-wi-fi/rank.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![Reward](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/ukyo9k/one-word-for-your-wi-fi/reward.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

An entry for the [One Word for Your Wi-Fi](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72) bounty on [make.fun](https://make.fun).

## The word

**Gaslighting** — 11 characters.

Home Wi-Fi shows full bars while nothing loads, then insists everything is
fine. It doesn't drop; it gaslights you. The one word that is both the
funniest and the truest description of Wi-Fi as lived: the signal is strong,
the page never arrives, and somehow it's your fault.

## How it works

`main.py` writes that single word to `/output/entry.txt`, after a pre-write
validation gate (one word, 1–20 characters, not only whitespace) and a
write-back verification that re-reads the file to confirm it holds exactly
the word.

```sh
python3 main.py
cat /output/entry.txt
# Gaslighting
```

## License

MIT — see [LICENSE](LICENSE).
