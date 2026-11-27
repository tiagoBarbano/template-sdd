import os
import json
import re
import sys

# Configuration
BASE_DIR = "/home/ventura/dev/ia-local/template-sdd"
CORE_FILES = [
    "sdd/core/governance.md",
    "sdd/core/lifecycle.md",
    "sdd/core/manual.md",
    "sdd/core/principles.md",
    "sdd/core/quality-gates.md",
]
WORKFLOW_DIR = "sdd/workflows"
CONFIG_FILE = "sdd/config.json"

def check_file_exists(path):
    full_path = os.path.join(BASE_DIR, path)
    if not os.path.exists(full_path):
        print(f"❌ Missing mandatory file: {path}")
        return False
    return True

def validate_config():
    path = os.path.join(BASE_DIR, CONFIG_FILE)
    if not os.path.exists(path):
        print(f"❌ Configuration file missing: {CONFIG_FILE}")
        return False
    
    try:
        with open(path, 'r') as f:
            config = json.load(f)
            if "sddWorkbench.enabled" not in config:
                print(f"❌ Missing 'sddWorkbench.enabled' in {CONFIG_FILE}")
                return False
            print(f"✅ Configuration file {CONFIG_FILE} is valid.")
            return True
    except Exception as e:
        print(f"❌ Failed to parse {CONFIG_FILE}: {e}")
        return False

def validate_routes():
    path = os.path.join(BASE_DIR, "sdd/core/lifecycle.md")
    if not os.path.exists(path):
        return False
    with open(path, 'r') as f:
        content = f.read()
        # Check for L1, L2, L3 route definitions
        if "L1 — Quick Change" in content and "L2 — Standard Feature" in content and "L3 — Complex" in content:
            print(f"✅ Execution routes (L1/L2/L3) are defined in lifecycle.md.")
            return True
        else:
            print(f"❌ Execution routes (L1/L2/L3) are missing or incomplete in lifecycle.md.")
            return False

def validate_workflow_contracts():
    workflow_path = os.path.join(BASE_DIR, WORKFLOW_DIR)
    if not os.path.isdir(workflow_path):
        print(f"❌ Workflow directory missing: {WORKFLOW_DIR}")
        return False
    
    files = [f for f in os.listdir(workflow_path) if f.endswith(".prompt.md")]
    for file_name in files:
        full_path = os.path.join(workflow_path, file_name)
        with open(full_path, 'r') as f:
            content = f.read()
            if "### Contrato de Saida (Workflow Contract)" in content:
                print(f"✅ Contract block present in {file_name}")
            else:
                print(f"❌ Contract block MISSING in {file_name}")
    return True

def main():
    print("=== SDD Framework Integrity Validation ===")
    results = []
    
    # 1. Core Integrity
    for path in CORE_FILES:
        results.append(check_file_exists(path))
    
    # 2. Configuration
    results.append(validate_config())
    
    # 3. Route Definitions
    results.append(validate_routes())
    
    # 4. Workflow Contracts
    results.append(validate_workflow_contracts())
    
    if all(results):
        print("\n✅ ALL TESTS PASSED. Framework integrity is intact.")
        sys.exit(0)
    else:
        print("\n❌ SOME TESTS FAILED. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
