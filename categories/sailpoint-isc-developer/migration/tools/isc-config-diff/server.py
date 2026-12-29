"""Advisory, offline comparison of normalized ISC configuration inventories."""
from __future__ import annotations

import json
from typing import Any

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

mcp = FastMCP('ISC Configuration Inventory Diff')
MAX_BYTES = 1_000_000
MAX_OBJECTS = 500
MAX_PATHS = 100
RISK_AREAS = {
    'SOURCE': 'Review target endpoint, credentials, VA/cluster, schedules and connectivity.',
    'IDENTITY_PROFILE': 'Review authoritative source, mappings, profile priority and processing impact.',
    'LIFECYCLE_STATE': 'Review lifecycle transitions and potential access grants or removals.',
    'ROLE': 'Review assignment criteria, entitlements, enablement and unintended grants or revocations.',
    'ACCESS_PROFILE': 'Review entitlements, dependencies and access changes.',
    'WORKFLOW': 'Review triggers, enabled state, tenant-specific references and downstream actions.',
    'TRANSFORM': 'Review attribute consumers, mapping changes and processing effects.',
    'RULE': 'Review rule dependencies, permitted migration path and downstream effects.',
    'TRIGGER_SUBSCRIPTION': 'Review trigger activation, endpoint mapping and downstream side effects.',
    'CERTIFICATION_CAMPAIGN': 'Review campaign scope, reviewers, schedule and remediation settings.',
}


def inventory(snapshot: dict[str, Any]) -> tuple[dict[tuple[str, str], dict], bool]:
    if not isinstance(snapshot, dict) or not isinstance(snapshot.get('objects'), list) or not isinstance(snapshot.get('complete'), bool):
        raise ValueError('Each snapshot must contain a boolean complete and an objects array.')
    try:
        size = len(json.dumps(snapshot, ensure_ascii=True, allow_nan=False).encode())
    except (TypeError, ValueError):
        raise ValueError('Snapshot must contain valid JSON.') from None
    if size > MAX_BYTES or len(snapshot['objects']) > MAX_OBJECTS:
        raise ValueError('Snapshot exceeds the size or object limit.')
    result = {}
    for obj in snapshot['objects']:
        if not isinstance(obj, dict) or not isinstance(obj.get('type'), str) or not isinstance(obj.get('name'), str) or not isinstance(obj.get('config'), dict):
            raise ValueError('Every object needs string type/name and a config object.')
        kind, name = obj['type'].strip().upper(), obj['name'].strip()
        if not kind or not name or len(kind) > 80 or len(name) > 200:
            raise ValueError('Object type or name is empty or too long.')
        key = (kind, name)
        if key in result:
            raise ValueError('Duplicate object type and name; resolve ambiguity before comparison.')
        result[key] = obj['config']
    return result, snapshot['complete']


def paths(a: Any, b: Any, path: str = '$') -> list[str]:
    if type(a) is not type(b):
        return [path]
    if isinstance(a, dict):
        changed = []
        for key in sorted(a.keys() | b.keys()):
            part = path + '[' + json.dumps(key, ensure_ascii=True) + ']'
            if key not in a or key not in b:
                changed.append(part)
            else:
                changed.extend(paths(a[key], b[key], part))
            if len(changed) > MAX_PATHS:
                return changed[:MAX_PATHS + 1]
        return changed
    # Lists are compared as ordered values; no claims about item identity.
    return [] if a == b else [path]


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False))
def compare_inventories(source: dict[str, Any], target: dict[str, Any]) -> dict:
    """Compare normalized inventories, returning paths and review prompts, never values.

    Each input: {"complete": bool, "objects": [{"type": str, "name": str, "config": {...}}]}.
    This is NOT a raw ConfigHub export parser or a deployment preview.
    """
    left, left_complete = inventory(source)
    right, right_complete = inventory(target)
    changes = []
    for kind, name in sorted(left.keys() | right.keys()):
        key = (kind, name)
        if key not in right:
            status = 'source_only' if right_complete else 'source_only_target_incomplete'
            changed_paths = []
        elif key not in left:
            status = 'target_only' if left_complete else 'target_only_source_incomplete'
            changed_paths = []
        else:
            changed_paths = paths(left[key], right[key])
            status = 'different' if changed_paths else 'equal'
        if status == 'equal':
            continue
        entry = {'type': kind, 'name': name, 'status': status, 'changed_paths': changed_paths[:MAX_PATHS], 'paths_truncated': len(changed_paths) > MAX_PATHS}
        if kind in RISK_AREAS:
            entry['review_prompt'] = RISK_AREAS[kind]
        changes.append(entry)
    return {
        'changes': changes,
        'source_complete': left_complete,
        'target_complete': right_complete,
        'limitations': ['Advisory inventory diff only; not a ConfigHub preview or a deployment plan.', 'Matching uses exact type and name; renames and cross-tenant references require manual review.', 'Paths and names can be sensitive. Values are omitted; keys and names are not redacted.', 'Snapshot completeness is user-declared, not verified. No deletion or safety conclusion is implied.', 'Dependency, secret, schedule and access-impact coverage is not exhaustive.'],
    }


if __name__ == '__main__':
    mcp.run(transport='stdio')
