#!/usr/bin/env python3
"""Inspect the mcp.server module to understand the new API."""
import mcp.server
import mcp.types
import os, glob, inspect

base = os.path.dirname(mcp.server.__file__)
print("=== mcp.server directory ===")
for f in sorted(glob.glob(base + "/**/*.py", recursive=True)):
    rel = f.replace(base + "/", "")
    if not rel.endswith("__init__.py"):
        print(rel)

print("\n=== mcp.types key classes ===")
for name in ['Tool', 'TextContent', 'Resource', 'CallToolResult', 'ToolResult']:
    cls = getattr(mcp.types, name, None)
    if cls:
        try:
            src = inspect.getsource(cls)
            print(f"\n--- {name} ---")
            print(src[:800])
        except:
            print(f"{name}: (no source)")

print("\n=== Server methods ===")
s = mcp.server.Server("test")
for m in sorted(dir(s)):
    if not m.startswith("_"):
        print(m)

print("\n=== Server decorators/hooks ===")
for name in dir(mcp.server):
    if not name.startswith("_"):
        obj = getattr(mcp.server, name)
        if callable(obj):
            print(f"mcp.server.{name}")
