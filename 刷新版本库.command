#!/bin/zsh
cd "$(dirname "$0")" || exit 1
python3 .k65/index.py && open index.html
