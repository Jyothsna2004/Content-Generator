#!/usr/bin/env python3
"""
Installation script for AI Social Media Agent
Helps users install the correct dependencies based on their system
"""

import subprocess
import sys
import platform
import torch

def run_command(command):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"Error: {e.stderr}")
        return False

def check_gpu():
    """Check if CUDA GPU is available"""
    try:
        import torch
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            print(f"🎮 CUDA GPU detected: {gpu_name}")
            return True
        else:
            print("💻 No CUDA GPU detected, will use CPU")
            return False
    except ImportError:
        print("🔍 PyTorch not installed yet, checking system...")
        return False

def install_pytorch():
    """Install PyTorch based on system capabilities"""
    print("\n📦 Installing PyTorch...")
    
    # Check if NVIDIA GPU is available (basic check)
    try:
        result = subprocess.run("nvidia-smi", shell=True, capture_output=True)
        has_nvidia = result.returncode == 0
    except:
        has_nvidia = False
    
    if has_nvidia:
        print("🚀 Installing PyTorch with CUDA support...")
        pytorch_cmd = "pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118"
    else:
        print("💻 Installing PyTorch for CPU...")
        pytorch_cmd = "pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu"
    
    return run_command(pytorch_cmd)

def install_requirements():
    """Install other requirements"""
    print("\n📦 Installing other dependencies...")
    return run_command("pip install Flask requests beautifulsoup4 lxml Pillow diffusers transformers accelerate")

def main():
    print("🤖 AI Social Media Agent - Installation Script")
    print("=" * 50)
    
    print(f"🐍 Python version: {sys.version}")
    print(f"💻 Platform: {platform.system()} {platform.machine()}")
    
    # Check if pip is available
    if not run_command("pip --version"):
        print("❌ pip is not available. Please install pip first.")
        return False
    
    # Install PyTorch
    if not install_pytorch():
        print("❌ Failed to install PyTorch")
        return False
    
    # Install other requirements
    if not install_requirements():
        print("❌ Failed to install requirements")
        return False
    
    # Check GPU after installation
    print("\n🔍 Checking GPU availability...")
    check_gpu()
    
    print("\n✅ Installation completed successfully!")
    print("\n🚀 To start the application, run:")
    print("   python app.py")
    print("\n📍 Then open http://localhost:5000 in your browser")
    print("\n⚠️  Note: First startup will download Stable Diffusion model (~4GB)")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
