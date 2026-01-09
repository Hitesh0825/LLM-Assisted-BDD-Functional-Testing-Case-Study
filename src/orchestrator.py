"""
Main Orchestrator
Coordinates all components: LLM generation, validation, approval, and execution
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from llm_generator import LLMScenarioGenerator
from validator import ScenarioValidator
from approval import ApprovalManager
from executor import TestExecutor


class BDDTestingOrchestrator:
    """Main orchestrator for LLM-assisted BDD testing"""
    
    def __init__(self):
        self.llm_generator = LLMScenarioGenerator()
        self.validator = ScenarioValidator()
        self.approval_manager = ApprovalManager()
        self.executor = TestExecutor()
        self.reports_dir = "reports"
        os.makedirs(self.reports_dir, exist_ok=True)
    
    def process_requirements(self, requirements: str) -> dict:
        """
        Process business requirements through the complete workflow
        
        Args:
            requirements: Plain-English business requirements
            
        Returns:
            Complete processing results
        """
        print("\n" + "=" * 60)
        print("LLM-ASSISTED BDD FUNCTIONAL TESTING")
        print("=" * 60)
        
        results = {
            'requirements': requirements,
            'generated_scenarios': None,
            'validation_report': None,
            'happy_path_scenarios': [],
            'approval_record': None,
            'execution_result': None
        }
        
        # Step 1: Generate scenarios using LLM
        print("\n[Step 1/5] Generating Gherkin scenarios from requirements...")
        scenario_data = self.llm_generator.generate_scenarios(requirements)
        results['generated_scenarios'] = scenario_data
        
        # Save generated scenarios
        gherkin_content = self.llm_generator.convert_to_gherkin(scenario_data)
        gherkin_file = os.path.join(self.reports_dir, "generated_scenarios.feature")
        with open(gherkin_file, 'w', encoding='utf-8') as f:
            f.write(gherkin_content)
        print(f"✓ Scenarios generated and saved to {gherkin_file}")
        print(f"  - Feature: {scenario_data['feature_name']}")
        print(f"  - Total scenarios: {len(scenario_data['scenarios'])}")
        
        # Step 2: Validate scenarios
        print("\n[Step 2/5] Validating generated scenarios...")
        validation_report = self.validator.validate_scenarios(scenario_data)
        results['validation_report'] = validation_report
        
        # Print validation report
        validation_summary = self.validator.generate_validation_report(validation_report)
        print(validation_summary)
        
        # Save validation report
        validation_file = os.path.join(self.reports_dir, "validation_report.txt")
        with open(validation_file, 'w', encoding='utf-8') as f:
            f.write(validation_summary)
        print(f"\n✓ Validation report saved to {validation_file}")
        
        # Step 3: Filter happy path scenarios
        print("\n[Step 3/5] Filtering happy path scenarios for automation...")
        happy_path_scenarios = self.validator.filter_happy_path_scenarios(validation_report)
        results['happy_path_scenarios'] = happy_path_scenarios
        
        if not happy_path_scenarios:
            print("⚠ No valid happy path scenarios found. Cannot proceed with automation.")
            return results
        
        print(f"✓ Found {len(happy_path_scenarios)} happy path scenario(s) for automation")
        
        # Step 4: Request manual approval
        print("\n[Step 4/5] Requesting manual approval...")
        approval_record = self.approval_manager.request_approval(
            happy_path_scenarios,
            validation_report
        )
        results['approval_record'] = approval_record
        
        if not approval_record.get('approved'):
            print("\n⚠ Approval denied. Test execution cancelled.")
            return results
        
        # Step 5: Execute tests
        print("\n[Step 5/5] Executing automated tests...")
        feature_name = scenario_data['feature_name']
        feature_file = self.executor.save_scenarios_to_feature_file(
            happy_path_scenarios,
            feature_name
        )
        print(f"✓ Feature file created: {feature_file}")
        
        execution_result = self.executor.execute_tests(feature_file)
        results['execution_result'] = execution_result
        
        # Print execution summary
        execution_summary = self.executor.generate_execution_summary(execution_result)
        print(execution_summary)
        
        # Save execution summary
        execution_file = os.path.join(self.reports_dir, "execution_summary.txt")
        with open(execution_file, 'w', encoding='utf-8') as f:
            f.write(execution_summary)
        print(f"\n✓ Execution summary saved to {execution_file}")
        
        # Generate final report
        self.generate_final_report(results)
        
        return results
    
    def generate_final_report(self, results: dict):
        """Generate comprehensive final report"""
        report = []
        report.append("=" * 60)
        report.append("FINAL TESTING REPORT")
        report.append("=" * 60)
        report.append(f"\nOriginal Requirements:")
        report.append(f"  {results['requirements']}")
        
        if results['generated_scenarios']:
            report.append(f"\nGenerated Scenarios:")
            report.append(f"  Feature: {results['generated_scenarios']['feature_name']}")
            report.append(f"  Total: {len(results['generated_scenarios']['scenarios'])}")
        
        if results['validation_report']:
            summary = results['validation_report'].get('validation_summary', {})
            report.append(f"\nValidation Results:")
            report.append(f"  Valid: {summary.get('valid', 0)}")
            report.append(f"  Invalid: {summary.get('invalid', 0)}")
            report.append(f"  Happy Path: {summary.get('happy_path_count', 0)}")
        
        if results['approval_record']:
            report.append(f"\nApproval Status:")
            report.append(f"  {'✓ APPROVED' if results['approval_record'].get('approved') else '✗ DENIED'}")
            report.append(f"  Timestamp: {results['approval_record'].get('timestamp', 'Unknown')}")
        
        if results['execution_result']:
            exec_result = results['execution_result']
            report.append(f"\nExecution Results:")
            report.append(f"  Status: {exec_result.get('status', 'Unknown').upper()}")
            report.append(f"  Total: {exec_result.get('scenarios_total', 0)}")
            report.append(f"  Passed: {exec_result.get('scenarios_passed', 0)}")
            report.append(f"  Failed: {exec_result.get('scenarios_failed', 0)}")
        
        report.append("\n" + "=" * 60)
        
        final_report = "\n".join(report)
        report_file = os.path.join(self.reports_dir, "final_report.txt")
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(final_report)
        
        print(f"\n✓ Final report saved to {report_file}")


def main():
    """Main entry point"""
    # Sample business requirements
    sample_requirements = """
    The user management system should allow users to:
    1. Login with valid credentials
    2. Register new users with unique usernames
    3. Approve pending requests by request ID
    4. Handle invalid login attempts gracefully
    5. Prevent duplicate username registration
    """
    
    print("BDD Testing Orchestrator")
    print("=" * 60)
    
    # Allow custom requirements input
    use_custom = input("\nUse custom requirements? (yes/no, default: no): ").strip().lower()
    
    if use_custom in ['yes', 'y']:
        print("\nEnter your business requirements (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line == '' and lines and lines[-1] == '':
                break
            lines.append(line)
        requirements = '\n'.join(lines).strip()
    else:
        requirements = sample_requirements
        print(f"\nUsing sample requirements:\n{requirements}")
    
    # Process requirements
    orchestrator = BDDTestingOrchestrator()
    results = orchestrator.process_requirements(requirements)
    
    print("\n" + "=" * 60)
    print("PROCESSING COMPLETE")
    print("=" * 60)
    print("\nCheck the 'reports' directory for detailed reports and results.")


if __name__ == "__main__":
    main()

