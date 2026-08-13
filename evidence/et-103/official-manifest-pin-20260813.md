# ET-103 official CPython 3.14.7 manifest pin

Captured 2026-08-13 (read-only source review; no package download or runtime extraction).

## Primary sources

- Python 3.14 Windows documentation: <https://docs.python.org/3.14/using/windows.html>
  - `py install --target=<PATH> <TAG>` extracts to the target rather than doing a normal install.
  - The extracted runtime is not registered with `py`; no Start-menu or other shortcuts are created; it must be launched by directly executing its target `python.exe`.
  - `pymanager` is the unambiguous command when an older `py.exe` could take precedence.
- Python 3.14.7 release page: <https://www.python.org/downloads/release/python-3147/>
- Official Windows release manifest: <https://www.python.org/ftp/python/3.14.7/windows-3.14.7.json>

## Candidate A exact package identity

The official release manifest entry is:

| Field | Value |
|---|---|
| `id` | `pythoncore-3.14-64` |
| `company` | `PythonCore` |
| `tag` | `3.14-64` |
| `sort-version` | `3.14.7` |
| accepted install selector | `3.14.7-64` |
| executable | `.\\python.exe` |
| URL | `https://www.python.org/ftp/python/3.14.7/python-3.14.7-amd64.zip` |
| SHA-256 | `ac1a727a71738e11de80b76e975f9b8a258aea6412bfc31696b929d59c6aafd0` |

The Context B executor must use the release-specific manifest and exact ID, rather than the moving `3.14` alias:

```text
pymanager install --source=https://www.python.org/ftp/python/3.14.7/windows-3.14.7.json --target=<repository>\\.et103\\candidate-a\\python3147 --by-id pythoncore-3.14-64
```

This is the pre-execution definition only. It is not evidence of a completed materialization.

## Candidate B limitation

The same manifest has `pythonembed-3.14-64` with `sort-version` `3.14.7`, URL `https://www.python.org/ftp/python/3.14.7/python-3.14.7-embeddable-amd64.zip`, and SHA-256 `76c3c0384ab3f822486f32450f3a4d20f5d65ad0ec32ee34290971aa0eb817e6`.

Python's official Windows documentation states that the embeddable distribution does not include Tcl/Tk. It is therefore not suitable as the expected base for the subsequent Tcl/Tk source-runtime qualification, regardless of its isolation properties.
