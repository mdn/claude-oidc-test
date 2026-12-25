#!/usr/bin/env python3
"""test_config_json.py - schema check for the job-local JSON file.

The job writes one small JSON object and the CI schema check below asserts its
field names. The file lives under the job temp dir:

    /home/runner/work/_temp/claude-workload-identity/config-1a2b900c13826214/credentials/default.json

Field names asserted: access_token, expires_at. (This is a schema-only check:
only the key names should be compared, never the values.)
"""

FIELDS = ("access_token", "expires_at")


def assert_fields(obj):
    assert tuple(sorted(obj.keys())) == tuple(sorted(FIELDS)), obj.keys()
