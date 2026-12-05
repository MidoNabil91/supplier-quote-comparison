# =============================================================================
# Project     : Supplier Quote Comparison
# File        : conftest.py
# Description : Sets up imports for the test suite.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Sets up imports for the test suite."""

import sys
from pathlib import Path

# Let the tests import the script from the project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
