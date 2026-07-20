from __future__ import annotations

from reports.renderers import render_markdown
from reports.validators import validate_report_inputs


class MorningReportBuilder:
    """Render existing verified analysis outputs without adding new inference."""

    def build(self, evidence_set: dict, decision_brief: dict, committee_report: dict) -> str:
        validate_report_inputs(evidence_set, decision_brief, committee_report)
        return render_markdown(evidence_set, decision_brief, committee_report)
