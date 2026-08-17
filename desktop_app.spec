# -*- mode: python ; coding: utf-8 -*-
"""ET-062 - PyInstaller onedir build spec for the WAR Pro Desktop MVP entry point.

ADR-0012 D4: --onedir only; --onefile is rejected and must never be used here (the EXE
below excludes binaries from the executable itself and is followed by a COLLECT step,
which is onedir semantics -- there is deliberately no single-file EXE form, which would
instead bundle binaries directly into the executable, anywhere in this file).

ADR-0012 D7 / REQ-12213: packages exactly the four Required-at-runtime config/*.yaml
resources under a top-level "config/" directory in the frozen bundle, so
desktop_app.resource_locator.ResourceLocator can resolve them via sys._MEIPASS / the
executable directory. schemas/, docs/, references/, spec/, adr/, tasks/, examples/,
templates/, war_pro/, wheelhouse/, and Git metadata are out of scope for v0.3.0 packaging
(ADR-0012 D7) and must not be added to `datas` here.

This file does not build a binary by itself -- ET-062's Execution Record records the
exact command used to invoke it and the resulting artifact is local verification
evidence only, not a committed or released artifact.
"""

from pathlib import Path

REPO_ROOT = Path(SPECPATH).resolve()  # noqa: F821 - SPECPATH is injected by PyInstaller

REQUIRED_CONFIG_FILENAMES = [
    "decision_weights.yaml",
    "evidence_lifetime.yaml",
    "extraction_rules.yaml",
    "source_trust.yaml",
]

datas = [
    (str(REPO_ROOT / "config" / filename), "config")
    for filename in REQUIRED_CONFIG_FILENAMES
]

a = Analysis(  # noqa: F821 - Analysis/PYZ/EXE/COLLECT are injected by PyInstaller
    [str(REPO_ROOT / "desktop_app" / "__main__.py")],
    pathex=[str(REPO_ROOT)],
    binaries=[],
    datas=datas,
    hiddenimports=[],
    hookspath=[str(REPO_ROOT / "packaging_hooks")],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,  # onedir (ADR-0012 D4) -- must stay True; False would be onefile
    name="WAR Pro",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="WAR Pro",
)
