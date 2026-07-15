#!/bin/bash
set -uo pipefail

# Guard against a missing WORKDIR (running from "/" usually means the image
# forgot to set one, which breaks path assumptions).
if [ "$PWD" = "/" ]; then
    echo "Error: No working directory set. Set a WORKDIR in environment/Dockerfile."
    mkdir -p /logs/verifier
    echo 0 > /logs/verifier/reward.txt
    exit 0
fi

mkdir -p /logs/verifier

# pytest and pytest-json-ctrf are baked into environment/Dockerfile.
python -m pytest /tests/test_outputs.py -rA \
    --ctrf /logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
