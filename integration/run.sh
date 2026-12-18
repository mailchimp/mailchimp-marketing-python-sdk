#!/usr/bin/env bash
# Build the SDK wheel the way the release does, install it into a virtual
# environment in this separate project, and run the integration tests against
# the live API.
#
# Required environment variables:
#   MAILCHIMP_MARKETING_INTEGRATION_TEST_TOKEN  API token for the test account
#   MAILCHIMP_MARKETING_INTEGRATION_TEST_EMAIL  An address on a real domain; tests add +tags to it
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
root="$(dirname "$here")"
python="${PYTHON:-python3}"

: "${MAILCHIMP_MARKETING_INTEGRATION_TEST_TOKEN:?MAILCHIMP_MARKETING_INTEGRATION_TEST_TOKEN must be set}"
: "${MAILCHIMP_MARKETING_INTEGRATION_TEST_EMAIL:?MAILCHIMP_MARKETING_INTEGRATION_TEST_EMAIL must be set}"

cd "$here"
rm -rf .venv dist .pytest_cache
"$python" -m venv .venv
.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet -r requirements.txt

# The release runs `poetry build`; `python -m build` uses the same poetry-core
# backend from pyproject.toml to build the same wheel.
.venv/bin/python -m build --wheel --outdir "$here/dist" "$root"

.venv/bin/python -m pip install --quiet "$here"/dist/*.whl
.venv/bin/python -m pytest -v -s test
