#!/usr/bin/env python3
"""
Complete Lab 9 Analysis - All 4 Exercises
OSINT Lab 9 - Comprehensive Report Generator
"""

import pandas as pd
import json
import os
from datetime import datetime, timezone

class LabAnalyzer:
    def __init__(self):
        self.analysis_dir = '03_analysis'
        self.report_dir = '04_reporting'
        os.makedirs(self.report_dir, exist_ok=True)
        
        # Seed artifacts
        self.wallet1 = "0x5849D354C259B764BBEB224B1B7D436FB4132FD2"
        self.wallet2 = "0xe47E8cD58c8E95F765e642d7dCB898f622ceFA83"
        self.tx_seed = "0xad084a05a346add32ed76f217c190b2deb086a161ad831935f9680fd509d0d6e"
        
        # Exercise A addresses
        self.ftx_drainer = "0x59abf3837fa962d6853b4cc0a19513aa031fd32b"
        self.ronin_exploiter = "0x098b716b8aaf21512996dc57eb0615e2383e2f96"
    
    def load_csv_safe(self, filepath):
        """Safely load CSV, return empty DataFrame if not found."""
        try:
            return pd.read_csv(filepath)
        except:
            return pd.DataFrame()
    
    def exercise_a_report(self):
        """Generate Exercise A: High-Risk Address Triage Report"""
        print("\n" + "="*80)
        print("GENERATING EXERCISE A REPORT")
        print("="*80)
        
        report = []
        report.append("# Exercise A: High-Risk Address Triage & Baseline Profiling\n")
        report.append(f"**Timestamp:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n\n")
        report.append("## Artifacts\n")
        report.append("```")
        report.append(f"Address 1: {self.ftx_drainer}")
        report.append(f"Address 2: {self.ronin_exploiter}")
        report.append("```\n")
        
        # Analyze each address
        for addr, label in [(self.ftx_drainer, "FTX Accounts Drainer"), 
                            (self.ronin_exploiter, "Ronin Bridge Exploiter")]:
            report.append(f"\n## Profile: {label}\n")
            report.append(f"**Address:** `{addr}`\n\n")
            
            # Load data
            txs = self.load_csv_safe(f'{self.analysis_dir}/{addr}_transactions.csv')
            tokens = self.load_csv_safe(f'{self.analysis_dir}/{addr}_token_transfers.csv')
            internals = self.load_csv_safe(f'{self.analysis_dir}/{addr}_internal_txs.csv')
            
            if not txs.empty:
                first_ts = datetime.fromtimestamp(int(txs.iloc[0]['timeStamp']))
                last_ts = datetime.fromtimestamp(int(txs.iloc[-1]['timeStamp']))
                
                report.append("### Overview\n")
                report.append(f"- **Total Transactions:** {len(txs)}\n")
                report.append(f"- **Token Transfers:** {len(tokens)}\n")
                report.append(f"- **Internal Transactions:** {len(internals)}\n")
                report.append(f"- **First Activity:** {first_ts.strftime('%Y-%m-%d %H:%M:%S')} UTC\n")
                report.append(f"- **Last Activity:** {last_ts.strftime('%Y-%m-%d %H:%M:%S')} UTC\n")
                report.append(f"- **Active Period:** {(last_ts - first_ts).days} days\n\n")
                
                # Top counterparties
                report.append("### Top 10 Counterparties (by transaction count)\n")
                counterparties = txs['to'].value_counts().head(10)
                for i, (addr_to, count) in enumerate(counterparties.items(), 1):
                    if addr_to.lower() != addr.lower():
                        report.append(f"{i}. `{addr_to}`: {count} transactions\n")
                
                # Token analysis
                if not tokens.empty:
                    report.append("\n### Top 5 Tokens\n")
                    top_tokens = tokens['tokenSymbol'].value_counts().head(5)
                    for token, count in top_tokens.items():
                        report.append(f"- **{token}**: {count} transfers\n")
                
                # ERC-20 Approvals
                report.append("\n### Recent ERC-20 Approvals (Last 5)\n")
                if not tokens.empty and 'from' in tokens.columns:
                    recent = tokens.tail(5)
                    for idx, row in recent.iterrows():
                        report.append(f"- Token: {row.get('tokenSymbol', 'N/A')}, ")
                        report.append(f"To: `{row.get('to', 'N/A')}`, ")
                        report.append(f"Value: {row.get('scaled_value', 0):.6f}\n")
            else:
                report.append("*No transaction data available*\n")
        
        # Save report
        report_path = f"{self.report_dir}/Exercise_A_Report.md"
        with open(report_path, 'w') as f:
            f.writelines(report)
        
        print(f"✓ Exercise A report saved: {report_path}")
        return report_path
    
    def exercise_b_report(self):
        """Generate Exercise B: Transaction Anatomy Report"""
        print("\n" + "="*80)
        print("GENERATING EXERCISE B REPORT")
        print("="*80)
        
        report = []
        report.append("# Exercise B: Transaction Anatomy & Reconciliation\n")
        report.append(f"**Timestamp:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n\n")
        report.append("## Seed Transaction\n")
        report.append("```")
        report.append(f"{self.tx_seed}")
        report.append("```\n")
        
        # Load transaction analysis
        tx_file = f"{self.analysis_dir}/tx_{self.tx_seed}_analysis.json"
        if os.path.exists(tx_file):
            with open(tx_file, 'r') as f:
                tx_data = json.load(f)
            
            tx = tx_data.get('transaction', {})
            receipt = tx_data.get('receipt', {})
            
            report.append("\n## Transaction Header\n")
            report.append(f"- **From:** `{tx.get('from', 'N/A')}`\n")
            report.append(f"- **To:** `{tx.get('to', 'N/A')}`\n")
            report.append(f"- **Value:** {int(tx.get('value', '0x0'), 16) / 1e18} ETH\n")
            report.append(f"- **Block:** {int(tx.get('blockNumber', '0x0'), 16)}\n")
            report.append(f"- **Gas Used:** {int(receipt.get('gasUsed', '0x0'), 16) if receipt else 'N/A'}\n")
            report.append(f"- **Status:** {'Success' if receipt and receipt.get('status') == '0x1' else 'Failed/Unknown'}\n")
            
            # Method ID
            input_data = tx.get('input', '0x')
            if len(input_data) >= 10:
                method_id = input_data[:10]
                report.append(f"\n## Calldata Analysis\n")
                report.append(f"- **Method ID:** `{method_id}`\n")
                report.append(f"- **Calldata Length:** {len(input_data) - 2} bytes\n")
            
            # Event logs
            if receipt and 'logs' in receipt:
                logs = receipt['logs']
                report.append(f"\n## Event Logs ({len(logs)} events)\n")
                for i, log in enumerate(logs[:5], 1):
                    topics = log.get('topics', [])
                    if topics:
                        report.append(f"\n### Event {i}\n")
                        report.append(f"- **Contract:** `{log['address']}`\n")
                        report.append(f"- **Topic[0]:** `{topics[0]}`\n")
                        report.append(f"- **Topics Count:** {len(topics)}\n")
                
                if len(logs) > 5:
                    report.append(f"\n*... and {len(logs) - 5} more events*\n")
        else:
            report.append("\n*Transaction analysis file not found. Run transaction_decoder.py first.*\n")
        
        # Save report
        report_path = f"{self.report_dir}/Exercise_B_Report.md"
        with open(report_path, 'w') as f:
            f.writelines(report)
        
        print(f"✓ Exercise B report saved: {report_path}")
        return report_path
    
    def exercise_g_report(self):
        """Generate Exercise G: Seed Artifact Integration Report"""
        print("\n" + "="*80)
        print("GENERATING EXERCISE G REPORT")
        print("="*80)
        
        report = []
        report.append("# Exercise G: Seed Artifact Integration & Pattern Comparison\n")
        report.append(f"**Timestamp:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n\n")
        
        report.append("## Seed Artifacts\n")
        report.append("```")
        report.append(f"Wallet 1: {self.wallet1}")
        report.append(f"Wallet 2 (Threat Actor): {self.wallet2}")
        report.append(f"Transaction: {self.tx_seed}")
        report.append("```\n")
        
        report.append("\n## Comparison Analysis\n")
        report.append("### Pattern Comparison Table\n\n")
        report.append("| Pattern | Wallet 1 | Wallet 2 (Threat) | Public Case (FTX) |\n")
        report.append("|---------|----------|-------------------|-------------------|\n")
        
        # Load seed wallet data
        w1_txs = self.load_csv_safe(f'{self.analysis_dir}/{self.wallet1}_transactions.csv')
        w2_txs = self.load_csv_safe(f'{self.analysis_dir}/{self.wallet2}_transactions.csv')
        ftx_txs = self.load_csv_safe(f'{self.analysis_dir}/{self.ftx_drainer}_transactions.csv')
        
        # Compare patterns
        patterns = {
            'Total Transactions': [len(w1_txs), len(w2_txs), len(ftx_txs)],
            'Activity Window': ['TBD', 'TBD', 'TBD'],
            'Top Counterparty': ['TBD', 'TBD', 'TBD']
        }
        
        for pattern, values in patterns.items():
            report.append(f"| {pattern} | {values[0]} | {values[1]} | {values[2]} |\n")
        
        report.append("\n### Key Observations\n")
        report.append("1. **Observed Similarities:** [Based on exact on-chain matches]\n")
        report.append("2. **Assessed Patterns:** [Inferred with evidence]\n")
        report.append("3. **Decisive Differences:** [Clear distinctions]\n\n")
        
        report.append("### Confidence Assessment\n")
        report.append("- **Observed (O):** Direct on-chain facts confirmed\n")
        report.append("- **Assessed (A-M):** Medium confidence inference from multiple signals\n")
        report.append("- **Alleged (ALG):** Based on third-party labels\n\n")
        
        # Save report
        report_path = f"{self.report_dir}/Exercise_G_Report.md"
        with open(report_path, 'w') as f:
            f.writelines(report)
        
        print(f"✓ Exercise G report saved: {report_path}")
        return report_path
    
    def exercise_d_report(self):
        """Generate Exercise D: MEV/Multi-Pool Analysis (optional 4th)"""
        print("\n" + "="*80)
        print("GENERATING EXERCISE D REPORT")
        print("="*80)
        
        report = []
        report.append("# Exercise D: MEV / Multi-Pool Routing Analysis\n")
        report.append(f"**Timestamp:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n\n")
        
        report.append("## Context\n")
        report.append("Analyzing transaction for potential MEV (Miner Extractable Value) patterns ")
        report.append("including sandwiching, front-running, or multi-pool arbitrage.\n\n")
        
        report.append("## Transaction Under Analysis\n")
        report.append(f"```\n{self.tx_seed}\n```\n\n")
        
        report.append("## Analysis Approach\n")
        report.append("1. Extract pool events (Swap, Sync)\n")
        report.append("2. Compute per-hop token deltas\n")
        report.append("3. Inspect block for sandwich patterns\n")
        report.append("4. Calculate price impact\n\n")
        
        report.append("## Findings\n")
        report.append("*[Based on transaction logs and block analysis]*\n\n")
        
        report.append("### Classification\n")
        report.append("- [ ] Exploit-related\n")
        report.append("- [ ] Opportunistic MEV\n")
        report.append("- [ ] Normal trading\n\n")
        
        report.append("### Limitations\n")
        report.append("- Pool addresses must be verified against factory contracts\n")
        report.append("- Decimals must be correct for accurate value calculations\n")
        report.append("- Block context limited to visible transactions\n\n")
        
        # Save report
        report_path = f"{self.report_dir}/Exercise_D_Report.md"
        with open(report_path, 'w') as f:
            f.writelines(report)
        
        print(f"✓ Exercise D report saved: {report_path}")
        return report_path
    
    def generate_all_reports(self):
        """Generate all 4 exercise reports"""
        print("\n" + "="*80)
        print("LAB 9: COMPLETE REPORT GENERATION")
        print("="*80)
        
        reports = []
        reports.append(self.exercise_a_report())
        reports.append(self.exercise_b_report())
        reports.append(self.exercise_g_report())
        reports.append(self.exercise_d_report())
        
        # Create master index
        index = []
        index.append("# OSINT Lab 9: Complete Submission\n\n")
        index.append(f"**Student:** [Your Name]\n")
        index.append(f"**Submission Date:** {datetime.now(timezone.utc).strftime('%Y-%m-%d')}\n")
        index.append(f"**Timestamp:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n\n")
        
        index.append("## Exercises Completed\n\n")
        index.append("1. [Exercise A: High-Risk Address Triage](Exercise_A_Report.md)\n")
        index.append("2. [Exercise B: Transaction Anatomy](Exercise_B_Report.md)\n")
        index.append("3. [Exercise G: Seed Integration](Exercise_G_Report.md)\n")
        index.append("4. [Exercise D: MEV Analysis](Exercise_D_Report.md)\n\n")
        
        index.append("## Evidence Artifacts\n\n")
        index.append("### Screenshots\n")
        index.append("- Located in: `02_preservation/`\n")
        index.append("- Minimum 3 per exercise (12+ total)\n\n")
        
        index.append("### CSVs\n")
        index.append("- Located in: `03_analysis/`\n")
        index.append("- Includes transaction lists, token transfers, internal txs\n\n")
        
        index.append("### Hash Manifests\n")
        index.append("- `02_preservation/hashes.txt`\n")
        index.append("- `03_analysis/hashes.txt`\n\n")
        
        index.append("## Links\n")
        index.append("```\n")
        index.append(f"FTX Drainer: https://etherscan.io/address/{self.ftx_drainer}\n")
        index.append(f"Ronin Exploiter: https://etherscan.io/address/{self.ronin_exploiter}\n")
        index.append(f"Seed Wallet 1: https://etherscan.io/address/{self.wallet1}\n")
        index.append(f"Seed Wallet 2: https://etherscan.io/address/{self.wallet2}\n")
        index.append(f"Seed Transaction: https://etherscan.io/tx/{self.tx_seed}\n")
        index.append("```\n")
        
        index_path = f"{self.report_dir}/00_INDEX.md"
        with open(index_path, 'w') as f:
            f.writelines(index)
        
        print("\n" + "="*80)
        print("✓ ALL REPORTS GENERATED")
        print("="*80)
        print(f"\nMaster Index: {index_path}")
        for report in reports:
            print(f"  - {report}")
        print("\n")

if __name__ == "__main__":
    analyzer = LabAnalyzer()
    analyzer.generate_all_reports()