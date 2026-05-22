"""
Portfolio Analyzer Agent
Deep analysis of wallet holdings, PnL tracking, and asset allocation.
Powered by MiMo-V2.5-Pro for complex financial reasoning.
"""

import json
from dataclasses import dataclass
from typing import Optional


@dataclass
class TokenHolding:
    """Represents a single token holding."""
    symbol: str
    chain: str
    balance: float
    value_usd: float
    price_change_24h: float
    risk_score: float


@dataclass
class PortfolioAnalysis:
    """Complete portfolio analysis result."""
    total_value_usd: float
    holdings: list[TokenHolding]
    diversification_score: float
    pnl_24h: float
    pnl_7d: float
    risk_level: str
    recommendations: list[str]


# Known DeFi protocol categories for classification
DEFI_CATEGORIES = {
    "lending": ["aave", "compound", "morpho"],
    "dex": ["uniswap", "sushiswap", "curve", "aerodrome"],
    "yield": ["yearn", "convex", "stargate"],
    "staking": ["lido", "rocket-pool", "frax"],
}


class PortfolioAnalyzerAgent:
    """
    Analyzes wallet portfolios across multiple chains.
    Uses MiMo-V2.5-Pro for deep financial reasoning.
    """

    def __init__(self, api_client):
        self.api = api_client
        self.model = "mimo-v2.5-pro"
        self.token_budget = 450_000

    async def analyze_wallet(self, address: str, chains: list[str]) -> PortfolioAnalysis:
        """
        Comprehensive wallet analysis across chains.
        
        Steps:
        1. Fetch all token balances
        2. Calculate USD values
        3. Classify holdings by risk
        4. Generate recommendations
        """
        # Step 1: Fetch holdings
        holdings = await self._fetch_holdings(address, chains)

        # Step 2: Calculate totals
        total_value = sum(h.value_usd for h in holdings)

        # Step 3: Risk classification
        risk_scores = [h.risk_score for h in holdings]
        avg_risk = sum(risk_scores) / len(risk_scores) if risk_scores else 0

        # Step 4: Generate insights via MiMo
        analysis_prompt = self._build_analysis_prompt(holdings, total_value)
        recommendations = await self._get_recommendations(analysis_prompt)

        return PortfolioAnalysis(
            total_value_usd=total_value,
            holdings=holdings,
            diversification_score=self._calc_diversification(holdings),
            pnl_24h=sum(h.price_change_24h * h.value_usd for h in holdings) / 100,
            pnl_7d=0,  # Would need historical data
            risk_level=self._risk_level(avg_risk),
            recommendations=recommendations
        )

    async def _fetch_holdings(self, address: str, chains: list[str]) -> list[TokenHolding]:
        """Fetch token holdings from multiple chains."""
        holdings = []
        for chain in chains:
            # Would call actual blockchain APIs here
            # Placeholder for demonstration
            holdings.append(TokenHolding(
                symbol="ETH",
                chain=chain,
                balance=1.5,
                value_usd=3000.0,
                price_change_24h=2.5,
                risk_score=15.0
            ))
        return holdings

    def _build_analysis_prompt(self, holdings: list[TokenHolding], total: float) -> str:
        """Build the analysis prompt for MiMo."""
        holdings_text = "\n".join([
            f"- {h.symbol} ({h.chain}): ${h.value_usd:,.2f} ({h.value_usd/total*100:.1f}%)"
            for h in holdings
        ])

        return f"""Analyze this DeFi portfolio:

Total Value: ${total:,.2f}
Holdings:
{holdings_text}

Provide:
1. Diversification assessment
2. Risk concentration analysis
3. Top 3 optimization recommendations
4. Suggested rebalancing actions"""

    async def _get_recommendations(self, prompt: str) -> list[str]:
        """Get AI-powered recommendations from MiMo."""
        # Would call MiMo API here
        return [
            "Consider diversifying across more L2 networks",
            "Review token approvals for unused protocols",
            "Enable multi-sig for holdings > $10,000"
        ]

    def _calc_diversification(self, holdings: list[TokenHolding]) -> float:
        """Calculate diversification score (0-100)."""
        if not holdings:
            return 0

        total = sum(h.value_usd for h in holdings)
        if total == 0:
            return 0

        # Herfindahl-Hirschman Index (inverted for diversification)
        weights = [(h.value_usd / total) ** 2 for h in holdings]
        hhi = sum(weights)
        return max(0, min(100, (1 - hhi) * 100))

    def _risk_level(self, avg_risk: float) -> str:
        """Convert numeric risk to human-readable level."""
        if avg_risk < 20:
            return "LOW"
        elif avg_risk < 50:
            return "MEDIUM"
        elif avg_risk < 80:
            return "HIGH"
        return "CRITICAL"
