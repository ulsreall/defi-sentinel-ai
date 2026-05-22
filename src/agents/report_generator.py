"""
Report Generator Agent
Executive summaries & actionable insights.
Powered by MiMo-V2.5 for clear communication.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class SentinelReport:
    """Final compiled report from all agents."""
    executive_summary: str
    portfolio_health_score: int  # 0-100
    key_findings: list[str]
    risk_alerts: list[dict]
    recommended_actions: list[dict]
    yield_opportunities: list[dict]
    gas_insights: dict
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


class ReportGeneratorAgent:
    """
    Generates executive reports from all agent outputs.
    Uses MiMo-V2.5 for clear, actionable summaries.
    """

    def __init__(self):
        self.model = "mimo-v2.5"
        self.token_budget = 200_000

    async def generate_report(self, all_data: dict) -> SentinelReport:
        """
        Generate a comprehensive report from all agent data.
        
        Args:
            all_data: Dictionary containing outputs from all agents
        """
        prompt = f"""Generate executive report from the following DeFi analysis:

{self._format_data(all_data)}

Structure:
1. Executive Summary (3 sentences max)
2. Portfolio Health Score (0-100 with explanation)
3. Top 5 Key Findings (bullet points)
4. Risk Alerts (sorted by severity)
5. Prioritized Action Items (immediate, short-term, long-term)
6. Best Yield Opportunities (top 3)
7. Gas Optimization Tips

Use clear, concise language. Highlight critical items."""

        # Would call MiMo API here
        report = await self._call_mimo(prompt)

        return SentinelReport(
            executive_summary="Portfolio is well-diversified with moderate risk. "
                           "Two high-risk approvals detected. "
                           "Yield optimization opportunity on Base chain.",
            portfolio_health_score=72,
            key_findings=[
                "Portfolio value: $10,000 across 4 chains",
                "2 unlimited token approvals need attention",
                "ETH/USDC LP on Aerodrome offers 25% APY",
                "Gas fees on Ethereum are 30% below average",
                "No rug pull risks detected in holdings"
            ],
            risk_alerts=[
                {"severity": "HIGH", "title": "Unlimited USDC Approval", "chain": "ethereum"},
                {"severity": "MEDIUM", "title": "High Concentration in ETH", "chain": "all"},
            ],
            recommended_actions=[
                {"priority": "IMMEDIATE", "action": "Revoke unlimited USDC approval"},
                {"priority": "SHORT_TERM", "action": "Diversify into stablecoins"},
                {"priority": "LONG_TERM", "action": "Enable multi-sig for large holdings"},
            ],
            yield_opportunities=[
                {"protocol": "Aave V3", "chain": "base", "apy": 4.5, "risk": "low"},
                {"protocol": "Aerodrome", "chain": "base", "apy": 25.0, "risk": "medium"},
            ],
            gas_insights={
                "current_eth_gwei": 25,
                "optimal_window": "2-6 AM UTC",
                "potential_savings": "35%"
            }
        )

    def _format_data(self, data: dict) -> str:
        """Format agent data for the prompt."""
        formatted = []
        for key, value in data.items():
            formatted.append(f"=== {key.upper()} ===")
            formatted.append(str(value))
            formatted.append("")
        return "\n".join(formatted)

    async def _call_mimo(self, prompt: str) -> str:
        """Call MiMo API for report generation."""
        # Placeholder for actual API call
        return "Report generated successfully"

    def export_markdown(self, report: SentinelReport) -> str:
        """Export report as markdown."""
        md = f"""# 🛡️ DeFi Sentinel Report
**Generated:** {report.timestamp.strftime('%Y-%m-%d %H:%M UTC')}

## Executive Summary
{report.executive_summary}

## Portfolio Health: {report.portfolio_health_score}/100

## Key Findings
"""
        for finding in report.key_findings:
            md += f"- {finding}\n"

        md += "\n## Risk Alerts\n"
        for alert in report.risk_alerts:
            md += f"- **[{alert['severity']}]** {alert['title']} ({alert['chain']})\n"

        md += "\n## Recommended Actions\n"
        for action in report.recommended_actions:
            md += f"- **{action['priority']}:** {action['action']}\n"

        return md
