# 🛡️ DeFi Sentinel AI

**Multi-Agent On-Chain Intelligence Platform powered by MiMo AI**

DeFi Sentinel AI is an autonomous multi-agent system that monitors, analyzes, and protects DeFi portfolios across multiple blockchains using Xiaomi's MiMo reasoning models.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Portfolio    │  │   Threat     │  │   Yield      │  │
│  │  Analyzer     │  │   Detector   │  │   Optimizer  │  │
│  │  Agent        │  │   Agent      │  │   Agent      │  │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  │
│         │                 │                 │           │
│         └─────────────────┼─────────────────┘           │
│                           │                             │
│                    ┌──────▼───────┐                     │
│                    │  Orchestrator │                     │
│                    │  Engine       │                     │
│                    └──────┬───────┘                     │
│                           │                             │
│                    ┌──────▼───────┐                     │
│                    │  MiMo-V2.5   │                     │
│                    │  Pro API     │                     │
│                    └──────────────┘                     │
│                                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Gas Fee     │  │  Rug Pull    │  │  Report      │  │
│  │  Predictor   │  │  Scanner     │  │  Generator   │  │
│  │  Agent       │  │  Agent       │  │  Agent       │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## 🤖 6 Specialized AI Agents

| Agent | Model | Purpose |
|-------|-------|---------|
| **Portfolio Analyzer** | MiMo-V2.5-Pro | Deep analysis of wallet holdings, PnL tracking, asset allocation |
| **Threat Detector** | MiMo-V2.5-Pro | Real-time monitoring of suspicious on-chain activities |
| **Yield Optimizer** | MiMo-V2.5 | Cross-chain yield farming recommendations |
| **Gas Predictor** | MiMo-V2.5 | ML-based gas fee prediction across networks |
| **Rug Scanner** | MiMo-V2.5-Pro | Smart contract vulnerability & rug pull detection |
| **Report Generator** | MiMo-V2.5 | Executive summaries & actionable insights |

## 🛠️ Tech Stack

- **AI Models**: Xiaomi MiMo-V2.5-Pro (reasoning), MiMo-V2.5 (analysis)
- **Agent Framework**: Custom orchestration with async/await
- **Blockchain**: Multi-chain (Ethereum, Base, Arbitrum, Optimism)
- **Data Sources**: Etherscan, DeFiLlama, DEX APIs
- **Language**: Python 3.11+
- **Database**: SQLite + Redis cache

## 📊 Token Consumption

| Operation | Tokens/Op | Daily (100 users) |
|-----------|-----------|-------------------|
| Portfolio Scan | 450K | 45M |
| Threat Detection | 600K | 60M |
| Yield Analysis | 350K | 35M |
| Gas Prediction | 150K | 15M |
| Rug Scanning | 500K | 50M |
| Report Generation | 200K | 20M |
| **Total** | **2.25M** | **225M/day** |

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/ulsreall/defi-sentinel-ai.git
cd defi-sentinel-ai

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your MiMo API key

# Run
python src/orchestrator.py
```

## 📝 Environment Variables

```env
MIMO_API_KEY=your_mimo_api_key
MIMO_BASE_URL=https://api.xiaomimimo.com/v1
MIMO_MODEL_PRO=mimo-v2.5-pro
MIMO_MODEL_LITE=mimo-v2.5
ETHERSCAN_API_KEY=your_etherscan_key
DEFILLAMA_API_URL=https://api.llama.fi
```

## 🎯 Use Cases

1. **Portfolio Monitoring** - Track holdings across 10+ chains
2. **Threat Detection** - Get alerts before rug pulls happen
3. **Yield Optimization** - Find best APY opportunities
4. **Gas Optimization** - Transact at optimal gas prices
5. **Risk Assessment** - Score DeFi protocols by safety

## 📄 License

MIT License - See [LICENSE](LICENSE) for details

---

**Built with ❤️ using Xiaomi MiMo AI**
