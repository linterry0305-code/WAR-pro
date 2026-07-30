"""Application entry point for the Windows Desktop MVP: ``python -m desktop_app`` (ET-058).

Thin by design. This module wires the process's exit status to the Shell's ``main()`` and does
nothing else: it constructs no service, creates no window, parses no argument, and defines no
console or GUI script (``pyproject.toml`` is untouched, so the ADR-0008 / RCR-001 eight-package
dependency closure stays exactly eight packages).

Importing this module runs nothing -- the ``__name__`` guard below is the only executable
statement, and it fires only when the module is run as ``__main__``.
"""

from desktop_app.shell import main

if __name__ == "__main__":
    raise SystemExit(main())
