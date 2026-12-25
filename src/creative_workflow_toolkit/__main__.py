"""Allow running the toolkit with: python3 -m creative_workflow_toolkit"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
