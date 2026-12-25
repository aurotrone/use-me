"""python -m use_me.mcp: the 0.x module form of `use-me --mcp`, with the same own Chromium (never the user's
Chrome) and quiet stdout."""

import sys

from use_me.cli import _run_mcp_server

if __name__ == '__main__':
	sys.exit(_run_mcp_server('python -m use_me.mcp'))
