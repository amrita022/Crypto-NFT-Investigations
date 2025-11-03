#!/usr/bin/env python3
"""
Transaction Decoder and Tracer - V2 API
OSINT Lab 9 - Transaction Tracing Module
"""

import requests
import json
import os
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

class TransactionDecoder:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('ETHERSCAN_API_KEY')
        self.base_url = "https://api.etherscan.io/v2/api"
        
    def get_transaction(self, tx_hash):
        """Get transaction details."""
        params = {
            'chainid': '1',
            'module': 'proxy',
            'action': 'eth_getTransactionByHash',
            'txhash': tx_hash,
            'apikey': self.api_key
        }
        response = requests.get(self.base_url, params=params)
        return response.json()
    
    def get_transaction_receipt(self, tx_hash):
        """Get transaction receipt with logs."""
        params = {
            'chainid': '1',
            'module': 'proxy',
            'action': 'eth_getTransactionReceipt',
            'txhash': tx_hash,
            'apikey': self.api_key
        }
        response = requests.get(self.base_url, params=params)
        return response.json()
    
    def decode_method_id(self, method_id):
        """Lookup method ID in 4byte directory."""
        url = f"https://www.4byte.directory/api/v1/signatures/?hex_signature={method_id}"
        try:
            response = requests.get(url)
            data = response.json()
            if data['results']:
                return [r['text_signature'] for r in data['results']]
        except:
            pass
        return []
    
    def analyze_transaction(self, tx_hash, output_dir='03_analysis'):
        """Complete transaction analysis."""
        print(f"\n{'='*80}")
        print(f"TRANSACTION ANALYSIS: {tx_hash}")
        print(f"Timestamp: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
        print(f"{'='*80}\n")
        
        # Get transaction
        tx = self.get_transaction(tx_hash)
        if 'result' not in tx or not tx['result']:
            print("Error: Transaction not found")
            return
        
        tx_data = tx['result']
        
        # Basic info
        print("TRANSACTION HEADER:")
        print(f"  From: {tx_data.get('from', 'N/A')}")
        print(f"  To: {tx_data.get('to', 'N/A')}")
        print(f"  Value: {int(tx_data.get('value', '0x0'), 16) / 1e18} ETH")
        print(f"  Gas: {int(tx_data.get('gas', '0x0'), 16)}")
        print(f"  Gas Price: {int(tx_data.get('gasPrice', '0x0'), 16) / 1e9} Gwei")
        print(f"  Nonce: {int(tx_data.get('nonce', '0x0'), 16)}")
        print(f"  Block: {int(tx_data.get('blockNumber', '0x0'), 16)}")
        
        # Decode input data
        input_data = tx_data.get('input', '0x')
        if len(input_data) >= 10:
            method_id = input_data[:10]
            print(f"\nINPUT DATA:")
            print(f"  Method ID: {method_id}")
            
            signatures = self.decode_method_id(method_id)
            if signatures:
                print(f"  Possible Signatures:")
                for sig in signatures[:5]:
                    print(f"    - {sig}")
            else:
                print(f"  (No signatures found in 4byte.directory)")
            
            print(f"  Calldata Length: {len(input_data) - 2} bytes")
        
        # Get receipt and logs
        receipt = self.get_transaction_receipt(tx_hash)
        if 'result' in receipt and receipt['result']:
            receipt_data = receipt['result']
            
            print(f"\nRECEIPT:")
            print(f"  Status: {'Success' if receipt_data.get('status') == '0x1' else 'Failed'}")
            print(f"  Gas Used: {int(receipt_data.get('gasUsed', '0x0'), 16)}")
            print(f"  Cumulative Gas: {int(receipt_data.get('cumulativeGasUsed', '0x0'), 16)}")
            
            # Logs
            logs = receipt_data.get('logs', [])
            if logs:
                print(f"\nEVENT LOGS ({len(logs)} events):")
                for i, log in enumerate(logs[:10]):
                    topics = log.get('topics', [])
                    if topics:
                        event_sig = topics[0]
                        print(f"\n  Event {i+1}:")
                        print(f"    Address: {log['address']}")
                        print(f"    Topic[0] (Event Signature): {event_sig}")
                        if len(topics) > 1:
                            print(f"    Additional Topics: {len(topics)-1}")
                        print(f"    Data: {log['data'][:66]}..." if len(log['data']) > 66 else f"    Data: {log['data']}")
                
                if len(logs) > 10:
                    print(f"\n  ... and {len(logs)-10} more events")
        
        # Save analysis
        output_file = os.path.join(output_dir, f"tx_{tx_hash}_analysis.json")
        with open(output_file, 'w') as f:
            json.dump({
                'transaction': tx_data,
                'receipt': receipt_data if 'result' in receipt and receipt['result'] else None,
                'analysis_timestamp': datetime.now(timezone.utc).isoformat()
            }, f, indent=2)
        
        print(f"\n{'='*80}")
        print(f"Analysis saved to: {output_file}")
        print(f"{'='*80}\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python transaction_decoder.py <transaction_hash>")
        sys.exit(1)
    
    tx_hash = sys.argv[1]
    decoder = TransactionDecoder()
    decoder.analyze_transaction(tx_hash)
