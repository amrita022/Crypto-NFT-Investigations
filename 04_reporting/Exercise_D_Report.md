# Exercise D: MEV / Multi-Pool Routing Analysis
**Timestamp:** 2025-11-03T06:58:30Z

## Context
Analyzing transaction for potential MEV (Miner Extractable Value) patterns including sandwiching, front-running, or multi-pool arbitrage.

## Transaction Under Analysis
```
0xad084a05a346add32ed76f217c190b2deb086a161ad831935f9680fd509d0d6e
```

## Analysis Approach
1. Extract pool events (Swap, Sync)
2. Compute per-hop token deltas
3. Inspect block for sandwich patterns
4. Calculate price impact

## Findings
*[Based on transaction logs and block analysis]*

### Classification
- [ ] Exploit-related
- [ ] Opportunistic MEV
- [ ] Normal trading

### Limitations
- Pool addresses must be verified against factory contracts
- Decimals must be correct for accurate value calculations
- Block context limited to visible transactions

