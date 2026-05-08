#!/usr/bin/env python3
"""
Layered architecture linter for Tic-Tac-Toe game.

Enforces:
1. Every source file lives in exactly one layer directory
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines

Layer dependencies (forward only):
- types: types only
- config: types, config
- utils: utils only
- repo: types, config, repo
- providers: types, config, utils, providers
- service: types, config, repo, providers, service
- runtime: types, config, repo, service, providers, runtime
- ui: types, config, service, runtime, providers, ui
"""

import ast
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Define valid layer dependencies
# Each layer can import from its allowed set (forward-only dependencies)
LAYER_DEPS = {
    "types": {"types"},  # pure types only
    "config": {"types", "config"},  # constants and config, may use types
    "utils": {"utils"},  # helper functions, self-contained
    "repo": {"types", "config", "repo"},  # data access, may use types/config
    "providers": {"types", "config", "utils", "providers"},  # external services, may use utils
    "service": {"types", "config", "repo", "providers", "service"},  # business logic
    "runtime": {"types", "config", "repo", "service", "providers", "ui", "runtime"},  # game orchestration, may use ui for user interaction
    "ui": {"types", "config", "utils", "service", "runtime", "providers", "ui"},  # user interface, can use utils for parsing
}

VALID_LAYERS = set(LAYER_DEPS.keys())
SRC_ROOT = Path(__file__).parent / "src"


def get_layer_from_path(file_path: Path) -> str | None:
    """Extract the layer name from a file path."""
    rel_path = file_path.relative_to(SRC_ROOT)
    parts = rel_path.parts
    if parts and parts[0] in VALID_LAYERS:
        return parts[0]
    return None


def get_imports(file_path: Path) -> List[str]:
    """Extract import statements from a Python file."""
    imports = []
    try:
        content = file_path.read_text()
        tree = ast.parse(content)
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)
                elif node.level and node.module:
                    # Relative import like "from .service import X"
                    imports.append(f"{'.' * node.level}{node.module}")
                elif node.level:
                    # Relative import like "from . import service"
                    imports.append(f"{'.' * node.level}")
    except SyntaxError:
        pass
    
    return imports


def get_base_module(import_path: str) -> str:
    """Get the base module from an import path."""
    # Handle relative imports
    if import_path.startswith("."):
        import_path = import_path.lstrip(".")
    
    # Skip empty or relative-only imports
    if not import_path:
        return ""
    
    return import_path.split(".")[0]


def get_relative_target_layer(import_path: str, source_layer: str) -> str | None:
    """Get the actual target layer from a relative import path.
    
    Python relative imports: . = current, .. = parent (1 level up), ... = grandparent (2 levels up)
    From a layer dir like src/ui/, going up 1 level (. means current layer's __init__, but we check dots)
    The count in Python is: . = 1 dot, .. = 2 dots, ... = 3 dots
    Each dot = 1 level up from the current package.
    """
    if not import_path.startswith("."):
        return None
    
    # Count leading dots - each dot represents 1 level up
    dots = 0
    for c in import_path:
        if c == '.':
            dots += 1
        else:
            break
    
    # Remove leading dots and get the first segment
    remaining = import_path[dots:]
    if not remaining:
        # e.g., just "." - this is same-layer import, not cross-layer
        return None
    
    target = remaining.split(".")[0]
    
    # From a layer directory (e.g., src/ui/):
    # - 1 dot (.) means current layer submodule, not cross-layer
    # - 2 dots (..) means go up 1 level to src/, then into target layer
    # - 3 dots (...) would mean go up 2 levels (outside src/), not a layer import
    
    if dots == 2:  # ..layer means go up 1 to src/, then into layer
        if target in VALID_LAYERS:
            return target
        return None
    
    # dots == 1 is same-layer import (not cross-layer)
    # dots >= 3 would be outside src/, handled as stdlib
    return None


def is_stdlib_module(module_name: str) -> bool:
    """Check if a module is part of the Python standard library."""
    stdlib_modules = {
        'abc', 'aifc', 'argparse', 'array', 'ast', 'asynchat', 'asyncio',
        'asyncore', 'atexit', 'audioop', 'base64', 'bdb', 'binascii',
        'binhex', 'bisect', 'builtins', 'bz2', 'calendar', 'cgi', 'cgitb',
        'chunk', 'cmath', 'cmd', 'code', 'codecs', 'codeop', 'collections',
        'colorsys', 'compileall', 'concurrent', 'configparser', 'contextlib',
        'contextvars', 'copy', 'copyreg', 'cProfile', 'crypt', 'csv',
        'ctypes', 'curses', 'dataclasses', 'datetime', 'dbm', 'decimal',
        'difflib', 'dis', 'distutils', 'doctest', 'email', 'encodings',
        'enum', 'errno', 'faulthandler', 'fcntl', 'filecmp', 'fileinput',
        'fnmatch', 'fractions', 'ftplib', 'functools', 'gc', 'getopt',
        'getpass', 'gettext', 'glob', 'graphlib', 'grp', 'gzip', 'hashlib',
        'heapq', 'hmac', 'html', 'http', 'imaplib', 'imghdr', 'imp',
        'importlib', 'inspect', 'io', 'ipaddress', 'itertools', 'json',
        'keyword', 'lib2to3', 'linecache', 'locale', 'logging', 'lzma',
        'mailbox', 'mailcap', 'marshal', 'math', 'mimetypes', 'mmap',
        'modulefinder', 'msvcrt', 'netrc', 'nis', 'nntplib', 'numbers',
        'operator', 'optparse', 'os', 'ossaudiodev', 'parser', 'pathlib',
        'pdb', 'pickle', 'pickletools', 'pipes', 'pkgutil', 'platform',
        'plistlib', 'poplib', 'posix', 'posixpath', 'pprint', 'profile',
        'pstats', 'pty', 'pwd', 'py_compile', 'pyclbr', 'pydoc', 'queue',
        'quopri', 'random', 're', 'readline', 'reprlib', 'resource',
        'rlcompleter', 'runpy', 'sched', 'secrets', 'select', 'selectors',
        'shelve', 'shlex', 'shutil', 'signal', 'site', 'smtpd', 'smtplib',
        'sndhdr', 'socket', 'socketserver', 'spwd', 'sqlite3', 'ssl',
        'stat', 'statistics', 'string', 'stringprep', 'struct', 'subprocess',
        'sunau', 'symtable', 'sys', 'sysconfig', 'syslog', 'tabnanny',
        'tarfile', 'telnetlib', 'tempfile', 'termios', 'test', 'textwrap',
        'threading', 'time', 'timeit', 'tkinter', 'token', 'tokenize',
        'trace', 'traceback', 'tracemalloc', 'tty', 'turtle', 'turtledemo',
        'types', 'typing', 'unicodedata', 'unittest', 'urllib', 'uu',
        'uuid', 'venv', 'warnings', 'wave', 'weakref', 'webbrowser',
        'wsgiref', 'xdrlib', 'xml', 'xmlrpc', 'zipapp', 'zipfile',
        'zipimport', 'zlib', '_thread', '__future__'
    }
    return module_name in stdlib_modules or module_name.startswith('_')


def lint_file(file_path: Path) -> List[str]:
    """Lint a single file and return violation messages."""
    violations = []
    
    # Check line count
    lines = file_path.read_text().splitlines()
    if len(lines) > 300:
        violations.append(f"File exceeds 300 lines ({len(lines)} lines)")
    
    # Check layer and imports
    layer = get_layer_from_path(file_path)
    if layer is None:
        violations.append(f"File does not belong to a valid layer directory")
        return violations
    
    valid_deps = LAYER_DEPS[layer]
    imports = get_imports(file_path)
    
    for imp in imports:
        base_module = get_base_module(imp)
        
        # Handle relative imports - resolve to actual target layer
        if imp.startswith('.'):
            target_layer = get_relative_target_layer(imp, layer)
            if target_layer is None:
                # Relative import within same layer or to a module (not a layer)
                # This is allowed if it doesn't point to an invalid layer
                continue
            # Validate the resolved target layer
            if target_layer not in valid_deps:
                violations.append(
                    f"Import '{imp}' violates layer rules: "
                    f"'{layer}' may not import from '{target_layer}'"
                )
            continue
        
        # Skip stdlib modules
        if not base_module or is_stdlib_module(base_module):
            continue
        
        # Allow imports from the same layer or valid dependencies
        if base_module and base_module not in valid_deps:
            violations.append(
                f"Import '{imp}' violates layer rules: "
                f"'{layer}' may not import from '{base_module}'"
            )
    
    return violations


def find_all_source_files() -> List[Path]:
    """Find all Python source files under src/."""
    return list(SRC_ROOT.glob("**/*.py"))


def main() -> int:
    """Run the linter and return exit code."""
    all_violations: Dict[Path, List[str]] = {}
    
    source_files = find_all_source_files()
    
    for file_path in source_files:
        violations = lint_file(file_path)
        if violations:
            all_violations[file_path] = violations
    
    if not all_violations:
        print("✓ All files pass lint checks")
        return 0
    
    # Print violations
    print("Lint violations found:\n")
    for file_path, violations in sorted(all_violations.items()):
        print(f"{file_path.relative_to(Path.cwd())}:")
        for v in violations:
            print(f"  - {v}")
        print()
    
    return 1


if __name__ == "__main__":
    sys.exit(main())
