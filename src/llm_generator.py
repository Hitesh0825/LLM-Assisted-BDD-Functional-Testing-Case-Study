"""
LLM Integration Module for Gherkin Scenario Generation
Converts plain-English business requirements into BDD-style Gherkin scenarios
"""

import os
import json
from typing import List, Dict, Any
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class LLMScenarioGenerator:
    """Generates Gherkin scenarios from plain-English requirements using LLM"""
    
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY', '')
        if not api_key:
            print("Warning: OPENAI_API_KEY not found. Using mock mode.")
            self.client = None
            self.mock_mode = True
        else:
            self.client = OpenAI(api_key=api_key)
            self.mock_mode = False
        
        self.model = os.getenv('LLM_MODEL', 'gpt-4')
        self.temperature = float(os.getenv('LLM_TEMPERATURE', '0.3'))
    
    def generate_scenarios(self, requirements: str) -> Dict[str, Any]:
        """
        Generate Gherkin scenarios from plain-English requirements
        
        Args:
            requirements: Plain-English business requirements
            
        Returns:
            Dictionary containing generated scenarios and metadata
        """
        if self.mock_mode:
            return self._generate_mock_scenarios(requirements)
        
        prompt = self._build_prompt(requirements)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=self.temperature
            )
            
            content = response.choices[0].message.content
            return self._parse_llm_response(content, requirements)
            
        except Exception as e:
            print(f"Error calling LLM: {e}")
            print("Falling back to mock scenarios...")
            return self._generate_mock_scenarios(requirements)
    
    def _build_prompt(self, requirements: str) -> str:
        """Build the prompt for LLM"""
        return f"""
Analyze the following business requirements and generate comprehensive BDD-style Gherkin scenarios.

Business Requirements:
{requirements}

Please generate:
1. At least 2 positive (happy path) scenarios
2. At least 2 negative (error/edge case) scenarios
3. Use proper Gherkin syntax (Feature, Scenario, Given, When, Then, And, But)
4. Include scenarios for common actions: login, submit, approve, register
5. Make scenarios specific and testable

Format your response as JSON with the following structure:
{{
    "feature_name": "Feature name",
    "feature_description": "Brief description",
    "scenarios": [
        {{
            "name": "Scenario name",
            "type": "positive" or "negative",
            "steps": [
                {{"keyword": "Given", "text": "..."}},
                {{"keyword": "When", "text": "..."}},
                {{"keyword": "Then", "text": "..."}}
            ]
        }}
    ]
}}
"""
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for LLM"""
        return """You are an expert QA engineer specializing in BDD (Behavior-Driven Development) and Gherkin syntax. 
Your task is to convert business requirements into well-structured, testable Gherkin scenarios.
Always ensure scenarios are clear, specific, and follow proper Gherkin conventions."""
    
    def _parse_llm_response(self, content: str, original_requirements: str) -> Dict[str, Any]:
        """Parse LLM response and extract scenarios"""
        try:
            # Try to extract JSON from the response
            json_start = content.find('{')
            json_end = content.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = content[json_start:json_end]
                data = json.loads(json_str)
                return {
                    'feature_name': data.get('feature_name', 'User Management'),
                    'feature_description': data.get('feature_description', ''),
                    'scenarios': data.get('scenarios', []),
                    'original_requirements': original_requirements,
                    'generated_by': 'LLM'
                }
        except json.JSONDecodeError:
            pass
        
        # Fallback: try to parse as Gherkin directly
        return self._parse_gherkin_text(content, original_requirements)
    
    def _parse_gherkin_text(self, gherkin_text: str, original_requirements: str) -> Dict[str, Any]:
        """Parse Gherkin text format"""
        scenarios = []
        lines = gherkin_text.split('\n')
        current_scenario = None
        feature_name = "User Management"
        
        for line in lines:
            line = line.strip()
            if line.startswith('Feature:'):
                feature_name = line.replace('Feature:', '').strip()
            elif line.startswith('Scenario:'):
                if current_scenario:
                    scenarios.append(current_scenario)
                current_scenario = {
                    'name': line.replace('Scenario:', '').strip(),
                    'type': 'positive' if 'success' in line.lower() or 'valid' in line.lower() else 'negative',
                    'steps': []
                }
            elif current_scenario and (line.startswith('Given') or line.startswith('When') or 
                                      line.startswith('Then') or line.startswith('And') or 
                                      line.startswith('But')):
                keyword = line.split()[0]
                text = ' '.join(line.split()[1:])
                current_scenario['steps'].append({'keyword': keyword, 'text': text})
        
        if current_scenario:
            scenarios.append(current_scenario)
        
        return {
            'feature_name': feature_name,
            'feature_description': '',
            'scenarios': scenarios,
            'original_requirements': original_requirements,
            'generated_by': 'LLM (parsed)'
        }
    
    def _generate_mock_scenarios(self, requirements: str) -> Dict[str, Any]:
        """Generate mock scenarios when LLM is not available"""
        return {
            'feature_name': 'User Management System',
            'feature_description': 'Testing user authentication and management features',
            'scenarios': [
                {
                    'name': 'Successful login with valid credentials',
                    'type': 'positive',
                    'steps': [
                        {'keyword': 'Given', 'text': 'the user is on the login page'},
                        {'keyword': 'When', 'text': 'the user enters valid username "admin" and password "admin123"'},
                        {'keyword': 'And', 'text': 'the user clicks the login button'},
                        {'keyword': 'Then', 'text': 'the user should be logged in successfully'},
                        {'keyword': 'And', 'text': 'the dashboard should be displayed'}
                    ]
                },
                {
                    'name': 'User registration with new credentials',
                    'type': 'positive',
                    'steps': [
                        {'keyword': 'Given', 'text': 'the user is logged in'},
                        {'keyword': 'When', 'text': 'the user enters new username "newuser", email "new@example.com", and password "newpass123"'},
                        {'keyword': 'And', 'text': 'the user submits the registration form'},
                        {'keyword': 'Then', 'text': 'the user should be registered successfully'},
                        {'keyword': 'And', 'text': 'a success message should be displayed'}
                    ]
                },
                {
                    'name': 'Approve pending request',
                    'type': 'positive',
                    'steps': [
                        {'keyword': 'Given', 'text': 'the user is logged in'},
                        {'keyword': 'And', 'text': 'there is a pending request with ID "REQ001"'},
                        {'keyword': 'When', 'text': 'the user enters request ID "REQ001"'},
                        {'keyword': 'And', 'text': 'the user clicks the approve button'},
                        {'keyword': 'Then', 'text': 'the request should be approved'},
                        {'keyword': 'And', 'text': 'a success message should be displayed'}
                    ]
                },
                {
                    'name': 'Login fails with invalid credentials',
                    'type': 'negative',
                    'steps': [
                        {'keyword': 'Given', 'text': 'the user is on the login page'},
                        {'keyword': 'When', 'text': 'the user enters invalid username "wronguser" and password "wrongpass"'},
                        {'keyword': 'And', 'text': 'the user clicks the login button'},
                        {'keyword': 'Then', 'text': 'an error message should be displayed'},
                        {'keyword': 'And', 'text': 'the user should not be logged in'}
                    ]
                },
                {
                    'name': 'Registration fails with existing username',
                    'type': 'negative',
                    'steps': [
                        {'keyword': 'Given', 'text': 'the user is logged in'},
                        {'keyword': 'And', 'text': 'a user with username "admin" already exists'},
                        {'keyword': 'When', 'text': 'the user tries to register with username "admin"'},
                        {'keyword': 'And', 'text': 'the user submits the registration form'},
                        {'keyword': 'Then', 'text': 'an error message indicating username exists should be displayed'},
                        {'keyword': 'And', 'text': 'the user should not be registered'}
                    ]
                }
            ],
            'original_requirements': requirements,
            'generated_by': 'Mock Generator'
        }
    
    def convert_to_gherkin(self, scenario_data: Dict[str, Any]) -> str:
        """Convert scenario data to Gherkin format"""
        gherkin = f"Feature: {scenario_data['feature_name']}\n"
        if scenario_data.get('feature_description'):
            gherkin += f"  {scenario_data['feature_description']}\n\n"
        
        for scenario in scenario_data['scenarios']:
            gherkin += f"  Scenario: {scenario['name']}\n"
            for step in scenario['steps']:
                gherkin += f"    {step['keyword']} {step['text']}\n"
            gherkin += "\n"
        
        return gherkin

