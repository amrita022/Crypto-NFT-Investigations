# Screenshot Guide for Lab 9

## Required Screenshots (Minimum 12)

### Exercise A: High-Risk Address Triage (6 screenshots)

#### FTX Drainer Address
Open: https://etherscan.io/address/0x59abf3837fa962d6853b4cc0a19513aa031fd32b

1. **Overview** - Main page showing balance, tx count
   - Save as: `02_preservation/EXERA_ftx_overview_[UTC].png`
   
2. **ERC-20 Token Txns** - Click tab, show approvals
   - Save as: `02_preservation/EXERA_ftx_tokens_[UTC].png`
   
3. **Internal Txns** - Click tab, show internal transfers
   - Save as: `02_preservation/EXERA_ftx_internal_[UTC].png`

#### Ronin Bridge Exploiter
Open: https://etherscan.io/address/0x098b716b8aaf21512996dc57eb0615e2383e2f96

4-6. Repeat same 3 screenshots
   - `02_preservation/EXERA_ronin_overview_[UTC].png`
   - `02_preservation/EXERA_ronin_tokens_[UTC].png`
   - `02_preservation/EXERA_ronin_internal_[UTC].png`

### Exercise B: Transaction Anatomy (3 screenshots)

Open: https://etherscan.io/tx/0xad084a05a346add32ed76f217c190b2deb086a161ad831935f9680fd509d0d6e

7. **Transaction Overview** - Header info (from, to, value, gas)
   - Save as: `02_preservation/EXERB_tx_overview_[UTC].png`

8. **Logs Tab** - Click "Logs" to show events
   - Save as: `02_preservation/EXERB_tx_logs_[UTC].png`

9. **Internal Txns** - Click "Internal Txns" tab
   - Save as: `02_preservation/EXERB_tx_internal_[UTC].png`

### Exercise G: Seed Integration (3 screenshots)

#### Seed Wallet 1
Open: https://etherscan.io/address/0x5849D354C259B764BBEB224B1B7D436FB4132FD2

10. **Overview page**
    - Save as: `02_preservation/EXERG_wallet1_overview_[UTC].png`

#### Seed Wallet 2 (Threat Actor)
Open: https://etherscan.io/address/0xe47E8cD58c8E95F765e642d7dCB898f622ceFA83

11. **Overview page**
    - Save as: `02_preservation/EXERG_wallet2_overview_[UTC].png`

#### Comparison
12. **Side-by-side comparison** - Your choice of:
    - Token transfer patterns
    - Counterparty overlap
    - Timeline comparison
    - Save as: `02_preservation/EXERG_comparison_[UTC].png`

## Screenshot Requirements

✅ **Must include:**
- Full URL bar visible
- Etherscan domain clear
- Date/time visible (use UTC)
- Full page content
- High resolution (not blurry)

✅ **Format:**
- PNG only (lossless)
- No JPEG compression

✅ **Naming:**
- Format: `EXER[A/B/G/D]_artifact_description_YYYYMMDDThhmmssZ.png`
- Example: `EXERA_ftx_overview_20251103T063000Z.png`

## How to Take Screenshots on Mac

1. **Shift + Cmd + 4** - Select area
2. **Shift + Cmd + 3** - Full screen
3. Screenshots save to Desktop by default

## After Taking Screenshots
```bash
# Move to preservation folder
mv ~/Desktop/EXER*.png 02_preservation/

# Generate hashes
python hash_utility.py 02_preservation/

# Check what you have
ls -la 02_preservation/*.png
```
