DeFi Sentinel AI is a multi-agent on-chain intelligence platform powered by Xiaomi MiMo AI models. It uses 6 specialized AI agents orchestrated together to monitor, analyze, and protect DeFi portfolios across multiple blockchains.

The platform leverages MiMo-V2.5-Pro for complex reasoning tasks (portfolio analysis, threat detection, rug scanning) and MiMo-V2.5 for pattern recognition tasks (yield optimization, gas prediction, report generation).

Key Features:
• Portfolio Analyzer Agent - Deep wallet analysis with PnL tracking across 10+ chains
• Threat Detector Agent - Real-time monitoring of suspicious on-chain activities and risky approvals
• Yield Optimizer Agent - Cross-chain yield farming recommendations with risk-adjusted returns
• Gas Predictor Agent - ML-based gas fee prediction with optimal transaction timing
• Rug Scanner Agent - Smart contract vulnerability detection with 4-pass analysis
• Report Generator Agent - Executive summaries with actionable insights

Architecture: Async Python orchestration with chain-of-thought prompting. Each agent operates independently but shares context through the orchestrator engine. Total token consumption: ~2.25M per full scan, ~225M/day for 100 users.

Tech Stack: Python 3.11+, MiMo API, Web3.py, SQLite, Redis. Multi-chain support: Ethereum, Base, Arbitrum, Optimism.

Use Cases: Portfolio monitoring, threat detection, yield optimization, gas optimization, risk assessment. The platform provides proactive DeFi protection by analyzing on-chain data and generating actionable intelligence before risks materialize.
