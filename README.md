# bandwidth-delay-budget

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Calculate bandwidth-delay product, required window budgets and modeled window-limited throughput.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Path bit rates, RTT microseconds, window bytes and buffer multiplier |
| Output | BDP, modeled rates, shortfalls and buffer budget |
| Limits | Ignores real congestion, loss and overhead; no system tuning or actual traffic. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py input.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Networking #Tcp #Performance #BandwidthDelayProduct #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Compute exact bandwidth-delay product and window-limited throughput budgets for modeled network paths.

Python 3.10+, standard library only. Save this example as input.json and run `python tool.py input.json`.

```json
{
  "paths": [
    {
      "id": "lane-a",
      "rate_bps": 500000000,
      "rtt_us": 8000,
      "window_bytes": 262144
    },
    {
      "id": "lane-b",
      "rate_bps": 250000000,
      "rtt_us": 12000,
      "window_bytes": 524288
    }
  ],
  "buffer_multiplier": 2
}
```

Rate is bits per second, RTT is integer microseconds, and window is bytes. BDP is rounded up to a whole byte. The modeled window-limited rate is floor(window*8*1000000/RTT), capped at path capacity. Aggregate rate assumes independent simultaneously usable paths and no shared bottlenecks. The buffer estimate is BDP multiplied by a positive integer, not an OS tuning recommendation. Ignores loss, congestion control, overhead and real transport behavior. No network access or configuration changes.

Tests: `python -m unittest -v`.

MIT License. See LICENSE.
