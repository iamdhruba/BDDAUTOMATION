import os
import subprocess
import webbrowser
from pathlib import Path

def generate_allure_report():
    """Generate and open Allure HTML report"""
    
    # Check if allure-results exists
    if not os.path.exists('allure-results'):
        print("No allure-results found. Run tests first with Allure formatter.")
        return
    
    # Create allure-report directory
    os.makedirs('allure-report', exist_ok=True)
    
    try:
        # Try to generate report using allure command
        subprocess.run(['allure', 'generate', 'allure-results', '-o', 'allure-report', '--clean'], 
                      check=True, capture_output=True)
        print("Allure report generated successfully!")
        
        # Open the report
        report_path = Path('allure-report/index.html').absolute()
        webbrowser.open(f'file://{report_path}')
        
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Allure command not found. Install it with:")
        print("npm install -g allure-commandline")
        print("\nAlternatively, you can view JSON results in allure-results folder")

if __name__ == "__main__":
    generate_allure_report()