"""
Option 3: Install Dependencies First
Install all required dependencies for the SMO accuracy AI model
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"SUCCESS: {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install {package}: {e}")
        return False

def check_package(package):
    """Check if a package is already installed"""
    try:
        __import__(package)
        return True
    except ImportError:
        return False

def install_dependencies():
    """Install all required dependencies"""
    print("=== OPTION 3: INSTALL DEPENDENCIES ===")
    print("=" * 40)
    
    # Required packages
    packages = [
        "ultralytics",
        "opencv-python", 
        "easyocr",
        "yt-dlp",
        "torch",
        "torchvision",
        "pandas",
        "numpy",
        "scikit-learn"
    ]
    
    print("Installing dependencies for SMO accuracy AI model...")
    print("This may take a few minutes...")
    print()
    
    success_count = 0
    total_packages = len(packages)
    
    for package in packages:
        # Check if already installed
        if check_package(package.replace("-", "_")):
            print(f"SUCCESS: {package} already installed")
            success_count += 1
        else:
            if install_package(package):
                success_count += 1
            else:
                print(f"WARNING: {package} installation failed, but continuing...")
    
    print(f"\n=== INSTALLATION SUMMARY ===")
    print(f"Successfully installed: {success_count}/{total_packages} packages")
    
    if success_count >= total_packages * 0.8:  # 80% success rate
        print("SUCCESS: Dependencies installed successfully!")
        print("\nNow you can run:")
        print("   - Option 1: python run_youtube_video.py")
        print("   - Option 2: python run_downloaded_video.py")
        print("   - Direct: python master_pipeline.py")
    else:
        print("WARNING: Some dependencies failed to install")
        print("TIP: Try running as administrator or check your internet connection")
    
    print(f"\nINSTALLED PACKAGES:")
    for package in packages:
        status = "SUCCESS" if check_package(package.replace("-", "_")) else "FAILED"
        print(f"  {status}: {package}")

def test_imports():
    """Test if all imports work"""
    print(f"\n=== TESTING IMPORTS ===")
    
    test_packages = [
        ("ultralytics", "YOLO"),
        ("cv2", "OpenCV"),
        ("easyocr", "EasyOCR"),
        ("yt_dlp", "YouTube Downloader"),
        ("torch", "PyTorch"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
        ("sklearn", "Scikit-learn")
    ]
    
    all_working = True
    for package, name in test_packages:
        try:
            __import__(package)
            print(f"SUCCESS: {name} - Working")
        except ImportError:
            print(f"FAILED: {name} - Not working")
            all_working = False
    
    if all_working:
        print(f"\nSUCCESS: ALL IMPORTS WORKING! Ready to run the pipeline!")
    else:
        print(f"\nWARNING: Some imports failed. Try installing missing packages manually.")

if __name__ == "__main__":
    install_dependencies()
    test_imports()
