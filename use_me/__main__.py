"""Run the Use Me CLI with ``python -m use_me``."""

import sys

from use_me.cli import main

if __name__ == '__main__':
	result = main()
	if result is not None:
		sys.exit(result)
