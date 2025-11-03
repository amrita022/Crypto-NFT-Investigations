# OSINT Lab 9: Crypto & NFT Investigations

## Quick Start Guide

### 1. Setup Environment

```bash
# Activate virtual environment
source venv/bin/activate

# Verify installations
python --version
pip list
```

### 2. Configure Etherscan API

Edit `.env` file:
```
ETHERSCAN_API_KEY=your_actual_api_key_here
```

### 3. Running Scripts

#### Analyze an Address
```bash
python address_analyzer.py 0x59abf3837fa962d6853b4cc0a19513aa031fd32b
```

#### Decode a Transaction
```bash
python transaction_decoder.py 0x87528adfc5e121a6779eb42abd6c90118dd5c9fa953e4ba3ff3b871e2014e08e
```

#### Generate Hash Manifest
```bash
python hash_utility.py 03_analysis/
```

### 4. Working with Jupyter Notebook

```bash
# Install Jupyter if needed
pip install jupyter

# Start Jupyter
jupyter notebook

# Open: Lab9_Exercise_Template.ipynb
```

## Exercise Workflow

### For Each Exercise:

1. **Capture UTC Timestamp**
   ```python
   from datetime import datetime
   print(datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'))
   ```

2. **Take Screenshots**
   - Use Mac's Shift+Cmd+4 for selective screenshots
   - Save to `02_preservation/` directory
   - Name format: `EXERCISE_artifact_YYYYMMDDTHHMMSSZ.png`

3. **Run Analysis Scripts**
   ```bash
   python address_analyzer.py <address>
   python transaction_decoder.py <tx_hash>
   ```

4. **Archive Web Pages**
   - Visit: https://web.archive.org
   - Save each Etherscan page you analyze
   - Record the archive URL

5. **Generate Evidence Hashes**
   ```bash
   python hash_utility.py 02_preservation/
   ```

6. **Document Findings**
   - Use the Jupyter notebook template
   - Include 8-12 sentence explanation
   - List all limitations

## Required Deliverables Per Exercise

✅ **Links** (plaintext in code fences):
```
https://etherscan.io/address/0x...
https://etherscan.io/tx/0x...
https://web.archive.org/...
```

✅ **3+ Screenshots** with:
- Full URL bar visible
- UTC timestamp visible
- Clear naming: `exercise_artifact_UTC.png`

✅ **CSVs** with:
- Schema notes (columns, types, decimals)
- UTC timestamps
- Scaled token amounts

✅ **Hash Manifest**: `CASE_hashes.txt`

✅ **Explanation**: 8-12 sentences covering:
- Scope and seed artifacts
- Pivots and tabs used
- Key findings (headers, methods, events)
- Scaled amounts
- Counterparty rankings
- Limitations

## Seed Artifacts for Practice

```
Wallet 1: 0x5849D354C259B764BBEB224B1B7D436FB4132FD2
Threat-actor: 0xe47E8cD58c8E95F765e642d7dCB898f622ceFA83
Transaction: 0xad084a05a346add32ed76f217c190b2deb086a161ad831935f9680fd509d0d6e
```

## Common Pitfalls to Avoid

❌ Mixing local time with UTC
❌ Not scaling ERC-20 amounts by decimals
❌ Treating explorer labels as authoritative identity
❌ Ignoring Internal Transactions
❌ Using JPEG for screenshots (use PNG)
❌ Forgetting to hash artifacts

## File Structure

```
OSINT_Lab9/
├── 01_intake/          # Initial artifacts
├── 02_preservation/    # Screenshots, archives
├── 03_analysis/        # CSVs, JSON outputs
├── 04_reporting/       # Final reports
├── 99_aux/            # Auxiliary files
├── address_analyzer.py
├── transaction_decoder.py
├── hash_utility.py
├── Lab9_Exercise_Template.ipynb
├── activity_log.txt
├── .env               # API keys (never commit!)
└── README.md
```

## Resources

- **Etherscan**: https://etherscan.io
- **4byte Directory**: https://www.4byte.directory
- **Web Archive**: https://web.archive.org
- **Etherscan API Docs**: https://docs.etherscan.io

## Tips for Success

1. **Always use UTC timestamps** - Set your system/terminal to display UTC
2. **Scale token amounts** - Check decimals for every ERC-20 token
3. **Document everything** - Screenshots, timestamps, hashes
4. **Cross-validate** - Compare Etherscan with other explorers
5. **Preserve evidence** - Hash all artifacts immediately after capture
6. **State limitations** - Note label uncertainties, decode ambiguities

## Need Help?

Check the lab manual PDF for detailed procedures on:
- Address profiling (Section D)
- Transaction tracing (Section E)
- Smart contract analysis (Section G)
- Evidence preservation standards