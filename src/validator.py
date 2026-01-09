"""
Scenario Validation Module
Validates generated scenarios against known actions and BDD best practices
"""

import re
from typing import List, Dict, Any, Tuple


class ScenarioValidator:
    """Validates Gherkin scenarios for known actions and proper structure"""
    
    # Known actions that should be supported
    KNOWN_ACTIONS = [
        'login', 'logout', 'submit', 'approve', 'register', 'enter', 'click',
        'navigate', 'fill', 'select', 'verify', 'check', 'validate'
    ]
    
    # Required keywords for valid scenarios
    REQUIRED_KEYWORDS = ['Given', 'When', 'Then']
    
    def __init__(self):
        self.validation_results = []
    
    def validate_scenarios(self, scenario_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate all scenarios in the scenario data
        
        Args:
            scenario_data: Dictionary containing feature and scenarios
            
        Returns:
            Validation report with results for each scenario
        """
        self.validation_results = []
        feature_name = scenario_data.get('feature_name', 'Unknown Feature')
        scenarios = scenario_data.get('scenarios', [])
        
        validation_report = {
            'feature_name': feature_name,
            'total_scenarios': len(scenarios),
            'valid_scenarios': [],
            'invalid_scenarios': [],
            'happy_path_scenarios': [],
            'validation_summary': {}
        }
        
        for scenario in scenarios:
            is_valid, issues = self._validate_single_scenario(scenario)
            scenario_result = {
                'name': scenario.get('name', 'Unnamed'),
                'type': scenario.get('type', 'unknown'),
                'is_valid': is_valid,
                'issues': issues,
                'has_known_actions': self._check_known_actions(scenario),
                'scenario': scenario
            }
            
            if is_valid:
                validation_report['valid_scenarios'].append(scenario_result)
                if scenario.get('type') == 'positive':
                    validation_report['happy_path_scenarios'].append(scenario_result)
            else:
                validation_report['invalid_scenarios'].append(scenario_result)
            
            self.validation_results.append(scenario_result)
        
        # Generate summary
        validation_report['validation_summary'] = {
            'total': len(scenarios),
            'valid': len(validation_report['valid_scenarios']),
            'invalid': len(validation_report['invalid_scenarios']),
            'happy_path_count': len(validation_report['happy_path_scenarios']),
            'validation_rate': f"{(len(validation_report['valid_scenarios']) / len(scenarios) * 100):.1f}%" if scenarios else "0%"
        }
        
        return validation_report
    
    def _validate_single_scenario(self, scenario: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Validate a single scenario
        
        Returns:
            Tuple of (is_valid, list_of_issues)
        """
        issues = []
        steps = scenario.get('steps', [])
        
        # Check if scenario has steps
        if not steps:
            issues.append("Scenario has no steps")
            return False, issues
        
        # Check for required keywords
        step_keywords = [step.get('keyword', '').strip() for step in steps]
        has_given = any('Given' in kw for kw in step_keywords)
        has_when = any('When' in kw for kw in step_keywords)
        has_then = any('Then' in kw for kw in step_keywords)
        
        if not has_given:
            issues.append("Missing 'Given' step")
        if not has_when:
            issues.append("Missing 'When' step")
        if not has_then:
            issues.append("Missing 'Then' step")
        
        # Check step order (Given should come before When, When before Then)
        given_indices = [i for i, kw in enumerate(step_keywords) if 'Given' in kw]
        when_indices = [i for i, kw in enumerate(step_keywords) if 'When' in kw]
        then_indices = [i for i, kw in enumerate(step_keywords) if 'Then' in kw]
        
        if given_indices and when_indices and max(given_indices) > min(when_indices):
            issues.append("'Given' steps should come before 'When' steps")
        
        if when_indices and then_indices and max(when_indices) > min(then_indices):
            issues.append("'When' steps should come before 'Then' steps")
        
        # Check for empty step text
        for i, step in enumerate(steps):
            if not step.get('text', '').strip():
                issues.append(f"Step {i+1} has empty text")
        
        is_valid = len(issues) == 0
        return is_valid, issues
    
    def _check_known_actions(self, scenario: Dict[str, Any]) -> bool:
        """Check if scenario contains known actions"""
        steps = scenario.get('steps', [])
        all_text = ' '.join([step.get('text', '').lower() for step in steps])
        
        for action in self.KNOWN_ACTIONS:
            if action in all_text:
                return True
        
        return False
    
    def filter_happy_path_scenarios(self, validation_report: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Filter and return only happy path (positive) scenarios that are valid
        
        Args:
            validation_report: Validation report from validate_scenarios
            
        Returns:
            List of valid happy path scenarios
        """
        happy_path = []
        for scenario_result in validation_report.get('happy_path_scenarios', []):
            if scenario_result['is_valid'] and scenario_result['has_known_actions']:
                happy_path.append(scenario_result['scenario'])
        
        return happy_path
    
    def generate_validation_report(self, validation_report: Dict[str, Any]) -> str:
        """Generate a human-readable validation report"""
        report = []
        report.append("=" * 60)
        report.append("SCENARIO VALIDATION REPORT")
        report.append("=" * 60)
        report.append(f"\nFeature: {validation_report['feature_name']}")
        report.append(f"Total Scenarios: {validation_report['total_scenarios']}")
        
        summary = validation_report['validation_summary']
        report.append(f"\nValidation Summary:")
        report.append(f"  - Valid Scenarios: {summary['valid']}")
        report.append(f"  - Invalid Scenarios: {summary['invalid']}")
        report.append(f"  - Happy Path Scenarios: {summary['happy_path_count']}")
        report.append(f"  - Validation Rate: {summary['validation_rate']}")
        
        if validation_report['valid_scenarios']:
            report.append(f"\n✓ Valid Scenarios ({len(validation_report['valid_scenarios'])}):")
            for scenario in validation_report['valid_scenarios']:
                report.append(f"  - {scenario['name']} ({scenario['type']})")
        
        if validation_report['invalid_scenarios']:
            report.append(f"\n✗ Invalid Scenarios ({len(validation_report['invalid_scenarios'])}):")
            for scenario in validation_report['invalid_scenarios']:
                report.append(f"  - {scenario['name']}: {', '.join(scenario['issues'])}")
        
        if validation_report['happy_path_scenarios']:
            report.append(f"\n✓ Happy Path Scenarios Selected for Automation ({len(validation_report['happy_path_scenarios'])}):")
            for scenario in validation_report['happy_path_scenarios']:
                report.append(f"  - {scenario['name']}")
        
        report.append("\n" + "=" * 60)
        
        return "\n".join(report)

