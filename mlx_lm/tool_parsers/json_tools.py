# Copyright © 2025 Apple Inc.

import json
from typing import Any

tool_call_start = "<tool_call>"

tool_call_end = "</tool_call>"


def non_null_type(schema_type: Any) -> Any:
    """Reduce a nullable JSON schema type such as ["string", "null"] to "string"."""
    if isinstance(schema_type, list):
        types = [t for t in schema_type if t != "null"]
        if len(types) == 1:
            return types[0]
    return schema_type


def parse_tool_call(text, tools=None):
    return json.loads(text.strip())
