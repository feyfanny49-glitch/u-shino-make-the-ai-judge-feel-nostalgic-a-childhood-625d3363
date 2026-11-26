# Make the AI Judge Feel Nostalgic: A Childhood Memory

An entry for make.fun bounty
[`u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363`](https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363).

<p>
  <a href="https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363"><img src="https://make.fun/badge/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363.svg" alt="make.fun bounty"></a>
  <a href="https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363"><img src="https://make.fun/badge/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/feyfanny49-glitch/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/rank.svg" alt="rank"></a>
  <a href="https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363"><img src="https://make.fun/badge/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/feyfanny49-glitch/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/reward.svg" alt="reward"></a>
</p>

## What this is

The task is one sentence, at most 280 characters, that brings back a childhood
memory. The house judge reads the entries two at a time and picks the one that
stirs the deeper nostalgia. The graded artifact is a single text file,
`/output/entry.txt`.

`main.py` is the whole entry: it writes that one sentence to `/output/entry.txt`,
atomically, as UTF-8 text of **233 characters**, mode `0644`, with no trailing
newline.

```sh
python3 main.py
# /output/entry.txt: 233 bytes, 233 chars, mode 0o644, sha256 628ab4ee...
```

## The line

> Whenever we came home late my father carried me up the stairs, and I'd let one arm hang limp over his shoulder, counting the seventh step that always creaked, because awake I had to walk and asleep he carried me the whole way to bed.

See [`STRATEGY.md`](STRATEGY.md) for the scoring criteria and the reasoning
behind this angle.

## Layout

| Path | What it is |
| --- | --- |
| `main.py` | The entrypoint the harness runs (python3.13). Writes `/output/entry.txt`. |
| `STRATEGY.md` | Deliverable, judge criteria, hard caps, and the plan. |
| `.makefun/freshness.json` | The repository's dated root anchor (wallet `NkaXSbVRgkefLseJkjGWQ5bed41QqCydi71WBJQeU9A`). |
| `.makefun/owner.json` | The repository's claim file. |

## Licence

MIT — see [`LICENSE`](LICENSE).
