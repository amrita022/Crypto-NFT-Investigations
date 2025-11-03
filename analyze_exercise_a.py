#!/usr/bin/env python3
"""
Exercise A Analysis Script
"""

import pandas as pd
from datetime import datetime, timezone

print("="*80)
print("EXERCISE A: ANALYSIS SUMMARY")
print("="*80)

# Address 1: FTX Drainer
addr1 = "0x59abf3837fa962d6853b4cc0a19513aa031fd32b"
print(f"\n### ADDRESS 1: {addr1}")
print("Label: FTX Accounts Drainer\n")

# Load CSVs
try:
    txs1 = pd.read_csv(f'03_analysis/{addr1}_transactions.csv')
    tokens1 = pd.read_csv(f'03_analysis/{addr1}_token_transfers.csv')
    internals1 = pd.read_csv(f'03_analysis/{addr1}_internal_txs.csv')
    
    print(f"📊 Overview:")
    print(f"  Total Transactions: {len(txs1)}")
    print(f"  Token Transfers: {len(tokens1)}")
    print(f"  Internal Transactions: {len(internals1)}")
    
    # First and last activity
    first_ts = datetime.fromtimestamp(int(txs1.iloc[0]['timeStamp']))
    last_ts = datetime.fromtimestamp(int(txs1.iloc[-1]['timeStamp']))
    print(f"  First Activity: {first_ts.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print(f"  Last Activity: {last_ts.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print(f"  Active Period: {(last_ts - first_ts).days} days")
    
    # Top token interactions
    print(f"\n🪙 Top 5 Tokens by Transfer Count:")
    top_tokens = tokens1['tokenSymbol'].value_counts().head(5)
    for token, count in top_tokens.items():
        print(f"  {token}: {count} transfers")
    
    # Recent approvals (looking for suspicious patterns)
    print(f"\n⚠️ Total Token 'To' Interactions: {len(tokens1[tokens1['to'].str.lower() == addr1.lower()])}")
    
    # Top counterparties by value
    print(f"\n🔗 Top 5 Counterparties (Outbound):")
    counterparties = txs1[txs1['from'].str.lower() == addr1.lower()]['to'].value_counts().head(5)
    for addr, count in counterparties.items():
        if addr.lower() != addr1.lower():
            print(f"  {addr}: {count} txs")
    
except Exception as e:
    print(f"Error loading Address 1 data: {e}")

print("\n" + "="*80)

# Address 2: Ronin Bridge Exploiter
addr2 = "0x098b716b8aaf21512996dc57eb0615e2383e2f96"
print(f"\n### ADDRESS 2: {addr2}")
print("Label: Ronin Bridge Exploiter\n")

try:
    txs2 = pd.read_csv(f'03_analysis/{addr2}_transactions.csv')
    tokens2 = pd.read_csv(f'03_analysis/{addr2}_token_transfers.csv')
    internals2 = pd.read_csv(f'03_analysis/{addr2}_internal_txs.csv')
    
    print(f"📊 Overview:")
    print(f"  Total Transactions: {len(txs2)}")
    print(f"  Token Transfers: {len(tokens2)}")
    print(f"  Internal Transactions: {len(internals2)}")
    
    first_ts = datetime.fromtimestamp(int(txs2.iloc[0]['timeStamp']))
    last_ts = datetime.fromtimestamp(int(txs2.iloc[-1]['timeStamp']))
    print(f"  First Activity: {first_ts.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print(f"  Last Activity: {last_ts.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    
    print(f"\n🪙 Top 5 Tokens by Transfer Count:")
    top_tokens = tokens2['tokenSymbol'].value_counts().head(5)
    for token, count in top_tokens.items():
        print(f"  {token}: {count} transfers")
    
    print(f"\n🔗 Top 5 Counterparties (Outbound):")
    counterparties = txs2[txs2['from'].str.lower() == addr2.lower()]['to'].value_counts().head(5)
    for addr, count in counterparties.items():
        if addr.lower() != addr2.lower():
            print(f"  {addr}: {count} txs")
            
except Exception as e:
    print(f"Error loading Address 2 data: {e}")

print("\n" + "="*80)
print("Analysis complete. Use these findings for your report.")
print("="*80)
