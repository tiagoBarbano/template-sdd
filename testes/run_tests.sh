#!/bin/bash

# SDD Framework Test Runner
# This script executes the framework integrity validation suite.

echo "--- Running SDD Framework Integrity Tests ---"

python3 /home/ventura/dev/ia-local/template-sdd/testes/validate_framework.py

if [ $? -eq 0 ]; then
    echo "------------------------------------------"
    echo "✅ ALL TESTS PASSED"
    echo "------------------------------------------"
    exit 0
else
    echo "------------------------------------------"
    echo "❌ TESTS FAILED"
    echo "------------------------------------------"
    exit 1
fi
