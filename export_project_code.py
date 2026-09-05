
from __future__ import annotations

from pathlib import Path
from datetime import datetime
import os


# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent

OUTPUT_FILE = PROJECT_ROOT / "project_code_export.txt"


# ------------------------------------------------------------
# Safe file extensions
# ------------------------------------------------------------

SAFE_EXTENSIONS = {
    # Python
    ".py",
    ".pyw",

    # Notebooks
    ".ipynb",

    # Configuration
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".cfg",
    ".conf",

    # Documentation
    ".md",
    ".txt",
    ".rst",

    # Web
    ".html",
    ".htm",
    ".css",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",

    # Data / queries
    ".sql",
    ".graphql",

    # Shell / automation
    ".sh",
    ".bash",
    ".zsh",
    ".bat",
    ".cmd",
    ".ps1",

    # C / C++ / Java / other source
    ".c",
    ".h",
    ".cpp",
    ".hpp",
    ".java",
    ".cs",
    ".go",
    ".rs",

    # XML / schemas
    ".xml",
    ".xsd",

    # Docker / infrastructure
    ".dockerfile",

    # Environment-independent project files
    ".lock",
}


# ------------------------------------------------------------
# Special filenames that are safe even without an extension
# ------------------------------------------------------------

SAFE_FILENAMES = {
    "Dockerfile",
    "Makefile",
    "Procfile",
    "README",
    "LICENSE",
    "MANIFEST.in",
}


# ------------------------------------------------------------
# Files/directories that should NEVER be exported
# ------------------------------------------------------------

EXCLUDED_DIRECTORIES = {
    # Version control
    ".git",
    ".svn",
    ".hg",

    # Python environments
    ".venv",
    "venv",
    "env",
    "ENV",
    "virtualenv",

    # Python cache
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".tox",
    ".nox",

    # IDE/editor
    ".idea",
    ".vscode",

    # Node
    "node_modules",
    ".npm",
    ".yarn",

    # Build/package outputs
    "build",
    "dist",
    "site",
    "coverage",
    ".coverage",

    # Project-generated datasets
    "data",
    "datasets",
    "raw_data",
    "raw",
    "processed_data",

    # Machine-learning artefacts
    "models",
    "model",
    "trained_models",
    "checkpoints",
    "weights",

    # Generated figures/results
    "figures",
    "figure",
    "results",
    "reports",
    "tables",

    # Temporary files
    "tmp",
    "temp",
    ".tmp",
    ".cache",

    # Operating system metadata
    ".DS_Store",
}


# ------------------------------------------------------------
# Sensitive filenames
# ------------------------------------------------------------

EXCLUDED_FILENAMES = {
    # Environment / secrets
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
    ".env.test",
    ".env.staging",
    ".env.example",

    # Credentials
    "credentials.json",
    "credentials.yaml",
    "credentials.yml",
    "secrets.json",
    "secrets.yaml",
    "secrets.yml",
    "secret.json",
    "secret.yaml",
    "secret.yml",

    # Cloud credentials
    "service-account.json",
    "service_account.json",

    # SSH
    "id_rsa",
    "id_dsa",
    "id_ecdsa",
    "id_ed25519",
    "authorized_keys",

    # Certificate/private key files
    "private.key",
    "private.pem",
    "server.key",
    "server.pem",

    # Database dumps
    "database.sql",
    "dump.sql",

    # Local configuration
    "config.local.py",
    "settings.local.py",
}


# ------------------------------------------------------------
# Sensitive extensions
# ------------------------------------------------------------

EXCLUDED_EXTENSIONS = {
    # Private keys
    ".key",
    ".pem",
    ".p12",
    ".pfx",
    ".crt",
    ".cer",

    # Databases
    ".db",
    ".sqlite",
    ".sqlite3",

    # Archives
    ".zip",
    ".tar",
    ".gz",
    ".7z",
    ".rar",

    # Executables/binaries
    ".exe",
    ".dll",
    ".so",
    ".dylib",

    # Compiled Python
    ".pyc",
    ".pyo",

    # ML/data binaries
    ".pt",
    ".pth",
    ".ckpt",
    ".onnx",
    ".joblib",
    ".pkl",
    ".pickle",

    # Images
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".bmp",
    ".svg",
    ".webp",

    # Documents that aren't source
    ".pdf",
    ".docx",
    ".xlsx",
    ".pptx",

    # Audio/video
    ".mp3",
    ".mp4",
    ".wav",
    ".avi",
    ".mov",

    # Compiled/object files
    ".o",
    ".obj",
    ".class",
}


# ============================================================
# HELPERS
# ============================================================

def is_excluded_directory(path: Path) -> bool:

    return any(
        part in EXCLUDED_DIRECTORIES
        for part in path.parts
    )


def is_sensitive_filename(path: Path) -> bool:

    name = path.name.lower()

    # Exact sensitive filename
    if name in {
        filename.lower()
        for filename in EXCLUDED_FILENAMES
    }:
        return True

    # Anything beginning with .env
    if name == ".env" or name.startswith(".env."):
        return True

    # Common secret naming patterns
    sensitive_tokens = (
        "secret",
        "credential",
        "password",
        "passwd",
        "token",
        "api_key",
        "apikey",
        "access_key",
        "private_key",
    )

    # Be conservative.
    # A file such as secret_config.py should not be exported.
    if any(token in name for token in sensitive_tokens):
        return True

    return False


def is_safe_file(path: Path) -> bool:

    # Never export the exporter itself
    if path.resolve() == OUTPUT_FILE.resolve():
        return False

    # Sensitive filename
    if is_sensitive_filename(path):
        return False

    # Sensitive extension
    if path.suffix.lower() in EXCLUDED_EXTENSIONS:
        return False

    # __init__.py is explicitly allowed even when empty
    if path.name == "__init__.py":
        return True

    # Empty files are excluded
    try:
        if path.stat().st_size == 0:
            return False
    except OSError:
        return False

    # Explicit safe filename
    if path.name in SAFE_FILENAMES:
        return True

    # Safe extension
    if path.suffix.lower() in SAFE_EXTENSIONS:
        return True

    return False


def is_binary_file(path: Path) -> bool:
    """
    Basic binary detection.

    Reads a small portion of the file and checks for null bytes.
    """

    try:
        with path.open("rb") as file:
            chunk = file.read(4096)

        return b"\x00" in chunk

    except OSError:
        return True


def safe_read_text(path: Path) -> str | None:
    """Read a text file safely."""

    if is_binary_file(path):
        return None

    encodings = [
        "utf-8",
        "utf-8-sig",
        "cp1252",
        "latin-1",
    ]

    for encoding in encodings:
        try:
            return path.read_text(
                encoding=encoding
            )
        except UnicodeDecodeError:
            continue
        except OSError:
            return None

    return None


def relative_path(path: Path) -> Path:
    """Return path relative to project root."""

    return path.relative_to(PROJECT_ROOT)


# ============================================================
# DISCOVERY
# ============================================================

def discover_files():
    """
    Discover files that are safe to export.

    Returns:
        safe_files
        excluded_files
    """

    safe_files = []
    excluded_files = []

    for root, directories, files in os.walk(PROJECT_ROOT):

        root_path = Path(root)

        # Prevent os.walk from entering excluded directories.
        directories[:] = sorted(
            directory
            for directory in directories
            if directory not in EXCLUDED_DIRECTORIES
        )

        for filename in sorted(files):

            path = root_path / filename

            # Skip the output file itself
            if path.resolve() == OUTPUT_FILE.resolve():
                continue

            if is_excluded_directory(path):
                continue

            if is_safe_file(path):

                # Avoid exporting binary content even if extension is
                # accidentally included in the allowlist.
                if is_binary_file(path):
                    excluded_files.append(
                        (relative_path(path), "binary file")
                    )
                    continue

                safe_files.append(path)

            else:
                excluded_files.append(
                    (relative_path(path), "excluded")
                )

    safe_files.sort(
        key=lambda p: str(relative_path(p)).lower()
    )

    excluded_files.sort(
        key=lambda item: str(item[0]).lower()
    )

    return safe_files, excluded_files


# ============================================================
# DIRECTORY TREE / TABLE OF CONTENTS
# ============================================================

def build_tree(safe_files):
    """
    Build a text-based project tree using only files that will
    actually be exported.

    Empty directories therefore disappear automatically.
    """

    tree = {}

    for file_path in safe_files:

        parts = relative_path(file_path).parts

        current = tree

        for part in parts:

            current = current.setdefault(
                part,
                {}
            )

    return tree


def render_tree(tree, prefix=""):
    """Render nested dictionary as a readable tree."""

    lines = []

    items = sorted(tree.items())

    for index, (name, children) in enumerate(items):

        is_last = index == len(items) - 1

        connector = "└── " if is_last else "├── "

        lines.append(
            f"{prefix}{connector}{name}"
        )

        if children:

            extension = "    " if is_last else "│   "

            lines.extend(
                render_tree(
                    children,
                    prefix + extension
                )
            )

    return lines


# ============================================================
# EXPORT
# ============================================================

def export_project():

    print()
    print("=" * 70)
    print("PROJECT CODE EXPORT")
    print("=" * 70)
    print()

    print(f"Project root : {PROJECT_ROOT}")
    print(f"Output file  : {OUTPUT_FILE}")
    print()

    safe_files, excluded_files = discover_files()

    tree = build_tree(safe_files)

    tree_lines = render_tree(tree)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8",
        newline="\n"
    ) as output:

        # ====================================================
        # HEADER
        # ====================================================

        output.write(
            "=" * 80 + "\n"
        )

        output.write(
            "PROJECT CODE EXPORT\n"
        )

        output.write(
            "=" * 80 + "\n\n"
        )

        output.write(
            f"Generated : {timestamp}\n"
        )

        output.write(
            f"Project   : {PROJECT_ROOT.name}\n"
        )

        output.write(
            f"Files     : {len(safe_files)}\n"
        )

        output.write(
            "\n"
        )

        # ====================================================
        # TABLE OF CONTENTS
        # ====================================================

        output.write(
            "=" * 80 + "\n"
        )

        output.write(
            "TABLE OF CONTENTS / PROJECT STRUCTURE\n"
        )

        output.write(
            "=" * 80 + "\n\n"
        )

        output.write(
            f"{PROJECT_ROOT.name}/\n"
        )

        for line in tree_lines:
            output.write(
                line + "\n"
            )

        # ====================================================
        # SAFETY SUMMARY
        # ====================================================

        output.write(
            "\n"
        )

        output.write(
            "=" * 80 + "\n"
        )

        output.write(
            "EXPORT SAFETY RULES\n"
        )

        output.write(
            "=" * 80 + "\n\n"
        )

        output.write(
            "Excluded automatically:\n"
        )

        output.write(
            "- Environment files (.env and .env.*)\n"
        )

        output.write(
            "- Credential and secret files\n"
        )

        output.write(
            "- Private keys and certificates\n"
        )

        output.write(
            "- Databases and database dumps\n"
        )

        output.write(
            "- Binary files\n"
        )

        output.write(
            "- Archives\n"
        )

        output.write(
            "- Machine-learning model binaries\n"
        )

        output.write(
            "- Images, videos and other media\n"
        )

        output.write(
            "- Virtual environments\n"
        )

        output.write(
            "- Git/IDE/cache directories\n"
        )

        output.write(
            "- Generated datasets/results/figures\n"
        )

        output.write(
            "- Empty files, except __init__.py\n"
        )

        # ====================================================
        # FILE CONTENTS
        # ====================================================

        for file_path in safe_files:

            relative = relative_path(file_path)

            content = safe_read_text(file_path)

            if content is None:
                continue

            output.write(
                "\n\n"
            )

            output.write(
                "=" * 80 + "\n"
            )

            output.write(
                f"FILE: {relative}\n"
            )

            output.write(
                "=" * 80 + "\n\n"
            )

            output.write(
                content
            )

            if not content.endswith("\n"):
                output.write("\n")

    # ========================================================
    # CONSOLE SUMMARY
    # ========================================================

    print(
        f"✓ Exported {len(safe_files)} files"
    )

    print(
        f"✓ Excluded {len(excluded_files)} files"
    )

    print(
        f"✓ Saved to: {OUTPUT_FILE}"
    )

    print()

    print("=" * 70)
    print("EXPORT COMPLETE")
    print("=" * 70)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    export_project()