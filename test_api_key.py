#!/usr/bin/env python3
"""
Test Etherscan API Key - V2 API
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_api_key():
    api_key = os.getenv('ETHERSCAN_API_KEY')
    
    if not api_key:
        print("❌ ERROR: ETHERSCAN_API_KEY not found in .env file")
        return False
    
    print(f"✓ API Key found: {api_key[:8]}...{api_key[-4:]}")
    
    # Test the API - V2 endpoint
    test_address = "0x59abf3837fa962d6853b4cc0a19513aa031fd32b"
    url = "https://api.etherscan.io/v2/api"
    
    params = {
        'chainid': '1',
        'module': 'account',
        'action': 'balance',
        'address': test_address,
        'tag': 'latest',
        'apikey': api_key
    }
    
    print(f"\nTesting API with address: {test_address}")
    print("Making request to Etherscan V2 API...")
    
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        print(f"\nResponse Status Code: {response.status_code}")
        print(f"Response Data: {data}")
        
        if data.get('status') == '1':
            balance_wei = int(data['result'])
            balance_eth = balance_wei / 1e18
            print(f"\n✓ API KEY WORKS!")
            print(f"Balance: {balance_eth} ETH ({balance_wei} wei)")
            return True
        else:
            print(f"\n❌ API Error: {data.get('message', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    print("="*60)
    print("ETHERSCAN API KEY TESTER - V2")
    print("="*60)
    test_api_key()
    print("="*60)
