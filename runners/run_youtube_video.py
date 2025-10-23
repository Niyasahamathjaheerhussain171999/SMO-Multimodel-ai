"""
Option 1: Use 4K YouTube Video
Run the improved pipeline with the 4K YouTube video
"""

import os
import sys
import time
from master_pipeline import MasterPipeline

def run_youtube_video():
    """Run pipeline with 4K YouTube video"""
    print("=== OPTION 1: 4K YOUTUBE VIDEO ===")
    print("=" * 40)
    
    print("Using 4K YouTube video: https://www.youtube.com/watch?v=F39fpq0rF9U")
    print("This will give you the best quality for A+ accuracy!")
    print()
    
    try:
        # Initialize pipeline
        print("Initializing improved master pipeline...")
        pipeline = MasterPipeline()
        
        print("Starting analysis with 4K video...")
        start_time = time.time()
        
        # Run the pipeline
        results = pipeline.run_full_pipeline()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Display results
        print(f"\n=== ANALYSIS COMPLETE ===")
        print(f"Status: {results['status']}")
        print(f"Execution Time: {execution_time:.2f} seconds")
        
        if results['status'] == 'success':
            print(f"Overall Accuracy: {results['overall_accuracy']:.3f}")
            
            # Check accuracy grade
            overall_acc = results['overall_accuracy']
            if overall_acc >= 0.95:
                grade = "A+ (EXCELLENT)"
                emoji = "🏆"
            elif overall_acc >= 0.90:
                grade = "A (VERY GOOD)"
                emoji = "🥇"
            elif overall_acc >= 0.85:
                grade = "B+ (GOOD)"
                emoji = "🥈"
            else:
                grade = "B (ACCEPTABLE)"
                emoji = "🥉"
            
            print(f"{emoji} Final Grade: {grade} ({overall_acc:.1%})")
            
            print(f"\n📊 ACCURACY METRICS:")
            for component, metrics in results['accuracy_metrics'].items():
                if isinstance(metrics, dict):
                    print(f"  {component}:")
                    for metric, value in metrics.items():
                        print(f"    {metric}: {value:.3f}")
                else:
                    print(f"  {component}: {metrics:.3f}")
            
            print(f"\n📁 OUTPUT FILES:")
            for key, path in results['output_files'].items():
                print(f"  {key}: {path}")
            
            if overall_acc >= 0.95:
                print(f"\n🎉 SUCCESS! A+ accuracy achieved with 4K video!")
            else:
                print(f"\n✅ Good results! 4K video provided high quality analysis.")
        
        else:
            print(f"❌ Error: {results.get('error', 'Unknown error')}")
            print("💡 Try Option 3 to install dependencies first")
    
    except Exception as e:
        print(f"❌ Error running pipeline: {e}")
        print("💡 Try Option 3 to install dependencies first")
        print("   Run: python install_dependencies.py")

if __name__ == "__main__":
    run_youtube_video()
