"""
Option 2: Use Your Downloaded Video
Run the improved pipeline with your local video file
"""

import os
import sys
import time
from master_pipeline import MasterPipeline

def check_video_file():
    """Check if video file exists and guide user"""
    video_files = [
        'football_clip_hq.mp4',
        'football_video.mp4',
        'match_video.mp4',
        'video.mp4',
        'football.mp4'
    ]
    
    found_video = None
    for video_file in video_files:
        if os.path.exists(video_file):
            found_video = video_file
            break
    
    return found_video

def run_downloaded_video():
    """Run pipeline with downloaded video"""
    print("=== OPTION 2: USE YOUR DOWNLOADED VIDEO ===")
    print("=" * 50)
    
    # Check for video file
    video_file = check_video_file()
    
    if video_file:
        print(f"✅ Found video file: {video_file}")
        print(f"Using your downloaded video for analysis...")
    else:
        print("❌ No video file found!")
        print("\n📁 To use your downloaded video:")
        print("1. Put your video file in this folder")
        print("2. Rename it to one of these names:")
        for name in ['football_clip_hq.mp4', 'football_video.mp4', 'match_video.mp4', 'video.mp4', 'football.mp4']:
            print(f"   - {name}")
        print("3. Run this script again")
        return
    
    try:
        # Initialize pipeline
        print("\nInitializing improved master pipeline...")
        pipeline = MasterPipeline()
        
        # Update config to use local video
        pipeline.config['video_path'] = video_file
        pipeline.config['video_url'] = None  # Don't download, use local file
        
        print(f"Starting analysis with your video: {video_file}")
        start_time = time.time()
        
        # Run the pipeline
        results = pipeline.run_full_pipeline()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Display results
        print(f"\n=== ANALYSIS COMPLETE ===")
        print(f"Status: {results['status']}")
        print(f"Execution Time: {execution_time:.2f} seconds")
        print(f"Video Used: {video_file}")
        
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
                print(f"\n🎉 SUCCESS! A+ accuracy with your video!")
            else:
                print(f"\n✅ Good results! Your video provided quality analysis.")
        
        else:
            print(f"❌ Error: {results.get('error', 'Unknown error')}")
            print("💡 Try Option 3 to install dependencies first")
    
    except Exception as e:
        print(f"❌ Error running pipeline: {e}")
        print("💡 Try Option 3 to install dependencies first")
        print("   Run: python install_dependencies.py")

if __name__ == "__main__":
    run_downloaded_video()
