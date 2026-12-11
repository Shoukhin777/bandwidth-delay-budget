# bandwidth-delay-budget

Created and owned by Shoukhin.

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
