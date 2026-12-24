# One Image: Dog Pretending It Never Touched the Sofa Cushion

[![Bounty](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![Rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/adzinsyariif/dog-sofa-1224/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![Reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/adzinsyariif/dog-sofa-1224/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

A single 1024×1024 editorial-cartoon image: a golden retriever sits bolt
upright and proud in the middle of an exploded teal sofa cushion, halo
slightly crooked, one paw raised in a "wasn't me" denial, eyes wide and
looking anywhere but at the evidence. Fluff is piled across the rug,
feathers drift through the air, stuffing is stuck to his head, and a scrap
of cushion fabric hangs from his ear — none of which he acknowledges.

The artwork is drawn programmatically with Pillow at 2× scale and
downsampled for clean edges, then shipped pre-rendered as `entry.png`.

## How to run

```bash
python3 main.py
```

Standard library only. The script validates the bundled `entry.png`
(PNG signature, 1024×1024, at most 1 MiB) and copies it to
`/output/entry.png`, creating `/output` if needed and falling back to
`entry-output.png` beside the script when `/output` is not writable.
Paths resolve relative to the script file, so it can be run from any
working directory.
