# free signals: https://194-242-56-10.sslip.io/m/gh
"""Package entrypoint when invoked with python -m installer."""

import sys
from installer.cli import main

if __name__ == "__main__":
    sys.exit(main())
