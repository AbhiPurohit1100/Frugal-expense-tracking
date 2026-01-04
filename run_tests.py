"""
Run all tests and generate coverage report.
"""

import subprocess
import sys


def run_tests():
    """Run pytest with coverage."""
    print("="*60)
    print("Running Frugal Expense Tracker Test Suite")
    print("="*60)
    print()
    
    # Run pytest with coverage
    cmd = [
        "pytest",
        "tests/",
        "-v",
        "--cov=src",
        "--cov-report=html",
        "--cov-report=term-missing",
        "--cov-fail-under=85"
    ]
    
    result = subprocess.run(cmd)
    
    print()
    print("="*60)
    if result.returncode == 0:
        print("✓ All tests passed!")
        print("Coverage report generated in htmlcov/index.html")
    else:
        print("✗ Some tests failed.")
        print("Please review the output above.")
    print("="*60)
    
    return result.returncode


if __name__ == "__main__":
    sys.exit(run_tests())
