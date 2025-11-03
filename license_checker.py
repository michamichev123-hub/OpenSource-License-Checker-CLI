import argparse
import os
import json
from typing import List

# A simplified list of "allowed" licenses for demonstration.
# In a real tool, this would be a comprehensive, configurable list.
ALLOWED_LICENSES = [
    "MIT License",
    "Apache License 2.0",
    "BSD 3-Clause 'New' or 'Revised' License",
    "PLMPNZ" # The custom license is always compatible with itself
]

def check_license_compatibility(dependency_name: str, license_name: str, target_license: str) -> bool:
    """
    Checks if a dependency's license is compatible with the target license.
    For this example, we simply check if the license is in the ALLOWED_LICENSES list.
    """
    if license_name in ALLOWED_LICENSES:
        print(f"✅ [COMPATIBLE] {dependency_name}: {license_name}")
        return True
    else:
        print(f"❌ [INCOMPATIBLE] {dependency_name}: {license_name} (Incompatible with {target_license})")
        return False

def scan_project(target_license: str, dependencies_file: str):
    """
    Scans a mock dependencies file for license compatibility.
    """
    print(f"--- Scanning project for license compatibility with: {target_license} ---")
    
    if not os.path.exists(dependencies_file):
        print(f"Error: Dependencies file not found at {dependencies_file}")
        print("Please create a 'dependencies.json' file with a list of dependencies and their licenses.")
        return

    with open(dependencies_file, 'r', encoding='utf-8') as f:
        try:
            dependencies = json.load(f)
        except json.JSONDecodeError:
            print(f"Error: Could not parse JSON from {dependencies_file}")
            return

    incompatible_count = 0
    total_count = 0

    for dep in dependencies:
        total_count += 1
        name = dep.get("name", "Unknown Dependency")
        license_name = dep.get("license", "Unknown License")
        
        if not check_license_compatibility(name, license_name, target_license):
            incompatible_count += 1

    print("\n--- Scan Summary ---")
    print(f"Total Dependencies: {total_count}")
    print(f"Incompatible Licenses: {incompatible_count}")

    if incompatible_count > 0:
        print("STATUS: ⚠️ WARNING - Incompatible licenses found.")
    else:
        print("STATUS: ✅ OK - All licenses appear compatible.")


def main():
    parser = argparse.ArgumentParser(
        description="OpenSource License Checker CLI - Checks dependency license compatibility."
    )
    parser.add_argument(
        "--target-license",
        type=str,
        default="PLMPNZ",
        help="The target license to check compatibility against (e.g., 'PLMPNZ', 'MIT'). Default: PLMPNZ"
    )
    parser.add_argument(
        "--dependencies-file",
        type=str,
        default="dependencies.json",
        help="Path to the dependencies file (JSON format). Default: dependencies.json"
    )
    
    args = parser.parse_args()
    scan_project(args.target_license, args.dependencies_file)

if __name__ == "__main__":
    main()
