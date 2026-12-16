"""
Project 170: Python & System Environment Inspector
Concepts: sys, platform, os modules, system architecture detection.
"""
import sys
import platform
import os

def main():
    print("=== SYSTEM & ENVIRONMENT INSPECTOR ===")
    print(f"Operating System: {platform.system()} ({platform.release()})")
    print(f"OS Version:       {platform.version()}")
    print(f"Architecture:     {platform.machine()}")
    print(f"Processor:        {platform.processor()}")
    print(f"Python Version:   {platform.python_version()} ({platform.python_implementation()})")
    print(f"Working Dir:      {os.getcwd()}")
    print(f"CPU Core Count:   {os.cpu_count()}")

if __name__ == "__main__":
    main()
