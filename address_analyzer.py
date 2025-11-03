#!/usr/bin/env python3
"""
Ethereum Address Analyzer using Etherscan API V2
OSINT Lab 9 - Wallet Profiling Module
"""

import requests
import pandas as pd
import os
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

class AddressAnalyzer:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('ETHERSCAN_API_KEY')
        self.base_url = "https://api.etherscan.io/v2/api"
        
    def get_eth_balance(self, address):
        """Get ETH balance for an address."""
        params = {
            'chainid': '1',
            'module': 'account',
            'action': 'balance',
            'address': address,
            'tag': 'latest',
            'apikey': self.api_key
        }
        response = requests.get(self.base_url, params=params)
        data = response.json()
        
        if data['status'] == '1':
            wei_balance = int(data['result'])
            eth_balance = wei_balance / 1e18
            return {'wei': wei_balance, 'eth': eth_balance}
        return None
    
    def get_transactions(self, address, start_block=0, end_block=99999999):
        """Get normal transactions for an address."""
        params = {
            'chainid': '1',
            'module': 'account',
            'action': 'txlist',
            'address': address,
            'startblock': start_block,
            'endblock': end_block,
            'sort': 'asc',
            'apikey': self.api_key
        }
        response = requests.get(self.base_url, params=params)
        data = response.json()
        
        if data['status'] == '1':
            return pd.DataFrame(data['result'])
        return pd.DataFrame()
    
    def get_token_transfers(self, address):
        """Get ERC-20 token transfers."""
        params = {
            'chainid': '1',
            'module': 'account',
            'action': 'tokentx',
            'address': address,
            'sort': 'asc',
            'apikey': self.api_key
        }
        response = requests.get(self.base_url, params=params)
        data = response.json()
        
        if data['status'] == '1':
            df = pd.DataFrame(data['result'])
            if not df.empty:
                # Scale by decimals
                df['tokenDecimal'] = df['tokenDecimal'].astype(int)
                df['value'] = df['value'].astype(float)
                df['scaled_value'] = df.apply(
                    lambda row: row['value'] / (10 ** row['tokenDecimal']), 
                    axis=1
                )
            return df
        return pd.DataFrame()
    
    def get_internal_transactions(self, address):
        """Get internal transactions."""
        params = {
            'chainid': '1',
            'module': 'account',
            'action': 'txlistinternal',
            'address': address,
            'sort': 'asc',
            'apikey': self.api_key
        }
        response = requests.get(self.base_url, params=params)
        data = response.json()
        
        if data['status'] == '1':
            return pd.DataFrame(data['result'])
        return pd.DataFrame()
    
    def profile_address(self, address, output_dir='03_analysis'):
        """Complete address profiling workflow."""
        print(f"\n{'='*80}")
        print(f"ADDRESS PROFILE: {address}")
        print(f"Timestamp: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
        print(f"{'='*80}\n")
        
        # 1. Balance
        balance = self.get_eth_balance(address)
        if balance:
            print(f"ETH Balance: {balance['eth']:.6f} ETH ({balance['wei']} wei)")
        
        # 2. Normal transactions
        print("\nFetching normal transactions...")
        txs = self.get_transactions(address)
        if not txs.empty:
            print(f"Total Transactions: {len(txs)}")
            print(f"First Activity: {datetime.fromtimestamp(int(txs.iloc[0]['timeStamp'])).strftime('%Y-%m-%d %H:%M:%S UTC')}")
            print(f"Last Activity: {datetime.fromtimestamp(int(txs.iloc[-1]['timeStamp'])).strftime('%Y-%m-%d %H:%M:%S UTC')}")
            
            # Save CSV
            csv_path = os.path.join(output_dir, f"{address}_transactions.csv")
            txs.to_csv(csv_path, index=False)
            print(f"Saved: {csv_path}")
        
        # 3. Token transfers
        print("\nFetching ERC-20 token transfers...")
        tokens = self.get_token_transfers(address)
        if not tokens.empty:
            print(f"Token Transfers: {len(tokens)}")
            
            # Find approvals
            approvals = tokens[tokens['to'].str.lower() == address.lower()]
            if not approvals.empty:
                print(f"\nRecent Approvals Found: {len(approvals)}")
            
            csv_path = os.path.join(output_dir, f"{address}_token_transfers.csv")
            tokens.to_csv(csv_path, index=False)
            print(f"Saved: {csv_path}")
        
        # 4. Internal transactions
        print("\nFetching internal transactions...")
        internals = self.get_internal_transactions(address)
        if not internals.empty:
            print(f"Internal Transactions: {len(internals)}")
            csv_path = os.path.join(output_dir, f"{address}_internal_txs.csv")
            internals.to_csv(csv_path, index=False)
            print(f"Saved: {csv_path}")
        
        # 5. Counterparty analysis
        if not txs.empty:
            print("\nTop 10 Counterparties by Count:")
            counterparties_out = txs['to'].value_counts().head(10)
            counterparties_in = txs['from'].value_counts().head(10)
            
            print("\nOutbound:")
            for addr, count in counterparties_out.items():
                print(f"  {addr}: {count} transactions")
        
        print(f"\n{'='*80}")
        print("Profile Complete")
        print(f"{'='*80}\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python address_analyzer.py <ethereum_address>")
        sys.exit(1)
    
    address = sys.argv[1]
    analyzer = AddressAnalyzer()
    analyzer.profile_address(address)
