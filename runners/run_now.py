"""
Simple Runner - Run Your SMO Accuracy AI Model Now
"""

import os
import sys

def main():
    """Main function to run the analysis"""
    print("=== SMO ACCURACY AI MODEL - RUN NOW ===")
    print("=" * 45)
    print()
    
    print("Choose your option:")
    print("1. Use 4K YouTube Video (Recommended)")
    print("2. Use Your Downloaded Video")
    print("3. Show Current Results")
    print()
    
    # Check if we have existing results
    if os.path.exists("final_analysis_results.csv"):
        print("EXISTING RESULTS FOUND!")
        print("You already have analysis results:")
        print("- final_analysis_results.csv")
        print("- pass_events.csv") 
        print("- team_roster.csv")
        print()
        print("To see your results, run:")
        print("python show_results.py")
        print()
    
    # Try to run the pipeline directly
    print("Starting analysis...")
    try:
        from master_pipeline import MasterPipeline
        
        print("Initializing pipeline...")
        pipeline = MasterPipeline()
        
        print("Running analysis...")
        results = pipeline.run_full_pipeline()
        
        print("ANALYSIS COMPLETE!")
        print(f"Status: {results['status']}")
        print(f"Overall Accuracy: {results['overall_accuracy']:.3f}")
        
        if results['status'] == 'success':
            print("SUCCESS! Check the output/ folder for your results.")
        else:
            print(f"Error: {results.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"Error: {e}")
        print("Try installing dependencies first:")
        print("python install_dependencies.py")

if __name__ == "__main__":
    main()
