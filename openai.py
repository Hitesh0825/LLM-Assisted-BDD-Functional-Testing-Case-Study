"""
OpenAI API Key Setup Script
Helps configure OpenAI API key for LLM scenario generation
"""

import os
from pathlib import Path


def setup_openai_key():
    """Interactive script to set up OpenAI API key"""
    
    print("=" * 60)
    print("OpenAI API Key Setup")
    print("=" * 60)
    print("\nThis script will help you configure your OpenAI API key.")
    print("The API key is optional - the system works in mock mode without it.")
    print()
    
    # Check if .env file exists
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    # Create .env.example if it doesn't exist
    if not env_example.exists():
        env_example_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Application URL
APP_URL=http://localhost:8000

# LLM Model Configuration
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.3
"""
        env_example.write_text(env_example_content)
        print(f"[OK] Created {env_example} template file")
    
    # Check if .env already exists
    if env_file.exists():
        print(f"\n[WARNING] {env_file} already exists.")
        overwrite = input("Do you want to update it? (yes/no): ").strip().lower()
        if overwrite not in ['yes', 'y']:
            print("Setup cancelled. Existing .env file preserved.")
            return
    
    # Get API key from user
    print("\n" + "-" * 60)
    print("Option 1: Enter your OpenAI API key now")
    print("Option 2: Skip (system will use mock mode)")
    print("-" * 60)
    
    choice = input("\nEnter '1' to add API key, or '2' to skip: ").strip()
    
    api_key = None
    if choice == '1':
        api_key = input("\nEnter your OpenAI API key: ").strip()
        if not api_key:
            print("[INFO] No API key provided. Will use mock mode.")
            api_key = None
        else:
            print("[OK] API key received")
    else:
        print("[OK] Skipping API key setup. Mock mode will be used.")
    
    # Create .env file
    env_content = f"""# OpenAI API Configuration
# Get your API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY={api_key if api_key else 'your_openai_api_key_here'}

# Application URL
APP_URL=http://localhost:8000

# LLM Model Configuration
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.3
"""
    
    env_file.write_text(env_content)
    print(f"\n[OK] Created/Updated {env_file} file")
    
    if api_key:
        print("\n[SUCCESS] OpenAI API key configured successfully!")
        print("  The system will now use OpenAI API for scenario generation.")
    else:
        print("\n[SUCCESS] Setup complete (Mock Mode)")
        print("  The system will use mock scenarios.")
        print("  To add API key later, edit the .env file or run this script again.")
    
    print("\n" + "=" * 60)
    print("Setup Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Make sure .env is in .gitignore (it should be)")
    print("2. Never commit your API key to version control")
    print("3. Run 'python run_tests.py' to test the system")
    print()


if __name__ == "__main__":
    try:
        setup_openai_key()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user.")
    except Exception as e:
        print(f"\n[ERROR] Error during setup: {e}")
        print("You can manually create a .env file with:")
        print("OPENAI_API_KEY=your_api_key_here")

