"""
Manual Approval Mechanism
Handles manual approval process before test execution
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Any


class ApprovalManager:
    """Manages manual approval process for test scenarios"""
    
    def __init__(self, approval_file: str = "reports/approvals.json"):
        self.approval_file = approval_file
        self.ensure_approval_dir()
    
    def ensure_approval_dir(self):
        """Ensure the reports directory exists"""
        os.makedirs(os.path.dirname(self.approval_file), exist_ok=True)
    
    def request_approval(self, scenarios: List[Dict[str, Any]], 
                        validation_report: Dict[str, Any]) -> Dict[str, Any]:
        """
        Request manual approval for scenarios
        
        Args:
            scenarios: List of scenarios to approve
            validation_report: Validation report for context
            
        Returns:
            Approval result dictionary
        """
        print("\n" + "=" * 60)
        print("MANUAL APPROVAL REQUIRED")
        print("=" * 60)
        print(f"\nFeature: {validation_report.get('feature_name', 'Unknown')}")
        print(f"Number of scenarios pending approval: {len(scenarios)}")
        print("\nScenarios to be executed:")
        print("-" * 60)
        
        for i, scenario in enumerate(scenarios, 1):
            print(f"\n{i}. {scenario.get('name', 'Unnamed Scenario')}")
            print(f"   Type: {scenario.get('type', 'unknown')}")
            print("   Steps:")
            for step in scenario.get('steps', []):
                print(f"     {step.get('keyword', '')} {step.get('text', '')}")
        
        print("\n" + "-" * 60)
        print("\nValidation Summary:")
        summary = validation_report.get('validation_summary', {})
        print(f"  - Total Scenarios: {summary.get('total', 0)}")
        print(f"  - Valid Scenarios: {summary.get('valid', 0)}")
        print(f"  - Happy Path Scenarios: {summary.get('happy_path_count', 0)}")
        
        print("\n" + "=" * 60)
        
        # Request approval
        while True:
            response = input("\nDo you approve execution of these scenarios? (yes/no): ").strip().lower()
            if response in ['yes', 'y']:
                approval_result = self._record_approval(scenarios, validation_report, approved=True)
                print("\n✓ Approval granted. Proceeding with test execution...")
                return approval_result
            elif response in ['no', 'n']:
                approval_result = self._record_approval(scenarios, validation_report, approved=False)
                print("\n✗ Approval denied. Test execution cancelled.")
                return approval_result
            else:
                print("Please enter 'yes' or 'no'")
    
    def _record_approval(self, scenarios: List[Dict[str, Any]], 
                        validation_report: Dict[str, Any], 
                        approved: bool) -> Dict[str, Any]:
        """Record approval decision"""
        approval_record = {
            'timestamp': datetime.now().isoformat(),
            'feature_name': validation_report.get('feature_name', 'Unknown'),
            'approved': approved,
            'scenario_count': len(scenarios),
            'scenarios': [
                {
                    'name': s.get('name'),
                    'type': s.get('type')
                }
                for s in scenarios
            ],
            'validation_summary': validation_report.get('validation_summary', {})
        }
        
        # Load existing approvals
        approvals = []
        if os.path.exists(self.approval_file):
            try:
                with open(self.approval_file, 'r') as f:
                    approvals = json.load(f)
            except:
                approvals = []
        
        # Append new approval
        approvals.append(approval_record)
        
        # Save approvals
        with open(self.approval_file, 'w') as f:
            json.dump(approvals, f, indent=2)
        
        return approval_record
    
    def get_approval_history(self) -> List[Dict[str, Any]]:
        """Get approval history"""
        if os.path.exists(self.approval_file):
            try:
                with open(self.approval_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def generate_approval_report(self) -> str:
        """Generate approval report"""
        history = self.get_approval_history()
        
        if not history:
            return "No approval records found."
        
        report = []
        report.append("=" * 60)
        report.append("APPROVAL HISTORY")
        report.append("=" * 60)
        
        for record in history:
            report.append(f"\nTimestamp: {record.get('timestamp', 'Unknown')}")
            report.append(f"Feature: {record.get('feature_name', 'Unknown')}")
            report.append(f"Status: {'✓ APPROVED' if record.get('approved') else '✗ DENIED'}")
            report.append(f"Scenarios: {record.get('scenario_count', 0)}")
            report.append("-" * 60)
        
        return "\n".join(report)

