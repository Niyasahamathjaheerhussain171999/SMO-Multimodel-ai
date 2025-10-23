"""
Show Your Results - Display SMO Accuracy AI Model Results
"""

import os
import pandas as pd

def show_results():
    """Show the analysis results"""
    print("=== YOUR SMO ACCURACY AI MODEL RESULTS ===")
    print("=" * 50)
    
    # Check for results files
    result_files = {
        "final_analysis_results.csv": "Player Tracking Data",
        "pass_events.csv": "Pass Events",
        "team_roster.csv": "Team Assignments"
    }
    
    found_files = []
    for filename, description in result_files.items():
        if os.path.exists(filename):
            found_files.append((filename, description))
            print(f"SUCCESS: {description} - {filename}")
        else:
            print(f"MISSING: {description} - {filename}")
    
    if not found_files:
        print("\nNO RESULTS FOUND!")
        print("Run the analysis first:")
        print("python run_now.py")
        return
    
    print(f"\nFOUND {len(found_files)} RESULT FILES!")
    print()
    
    # Show details for each file
    for filename, description in found_files:
        print(f"=== {description.upper()} ===")
        try:
            df = pd.read_csv(filename)
            print(f"File: {filename}")
            print(f"Records: {len(df)}")
            print(f"Columns: {list(df.columns)}")
            
            if len(df) > 0:
                print("Sample data:")
                print(df.head(3).to_string())
            print()
            
        except Exception as e:
            print(f"Error reading {filename}: {e}")
            print()
    
    # Check for accuracy report
    if os.path.exists("accuracy_report.json"):
        print("=== ACCURACY REPORT ===")
        import json
        with open("accuracy_report.json", 'r') as f:
            report = json.load(f)
        
        print(f"Overall Accuracy: {report.get('overall_accuracy', 'N/A')}")
        print(f"Accuracy Grade: {report.get('accuracy_grade', 'N/A')}")
        print()
    
    print("=== SUMMARY ===")
    print("Your SMO accuracy AI model has generated:")
    for filename, description in found_files:
        print(f"- {description}")
    
    print("\nThese files contain all the data for your coach's dashboard!")
    print("You can now show these results to your team.")

if __name__ == "__main__":
    show_results()
