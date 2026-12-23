# Drug Traceability Using Blockchain Technology

A bachelor's major project (2024–2025) exploring how a blockchain-backed ledger can make pharmaceutical supply chains more transparent and harder to tamper with, so counterfeit or diverted drugs are easier to detect.

> **About this repository:** This is a clean, reconstructed version built from the original project report. The report contained Django view code (Chapter 9) and screenshots of a working local prototype, but not the full original codebase, templates, compiled contract (`Drug.json`), or Solidity source. The core traceability logic here is therefore re-implemented in a small, readable form that mirrors the report's design, and `contracts/Drug.sol` is a clean contract with the same responsibilities the report describes. It is not claimed to be the original code. See `docs/original-report-notes.md`.

## Problem

Drug supply chains involve manufacturers, distributors, pharmacies, hospitals, and patients. Paper records and centralized databases make it hard to verify where a drug came from, whether records were altered, and where a counterfeit product entered the chain. The project set out to provide:

- A decentralized, tamper-evident record of each drug and its tracing updates
- Transparency for supply-chain stakeholders (admin/manufacturer side and end users)
- Faster identification of a drug's current status and history

## Approach (as described in the report)

- **Admin module:** logs in, adds drug details (name, price, quantity, description, image), and updates tracing information (e.g. production → logistics/shipment).
- **User module:** signs up/logs in and views each drug's details and current tracing status. Users can represent pharmacies, distributors, or patients.
- **Blockchain layer:** an Ethereum smart contract (deployed locally with Truffle/Ganache-style tooling in the prototype) stored user records and drug tracing data. The Django backend talked to it through Web3.py (`getUser`/`addUser`, `getTracingData`/`setTracingData`).
- **Proposed architecture** in the report also discusses stakeholders (FDA, supplier, manufacturer, distributor, pharmacy, patient), a DApp front end, Web3/JSON-RPC APIs, and decentralized off-chain storage (IPFS/Filecoin) linked by hash.

## Tech stack

- **Original prototype:** Python, Django, Web3.py, Ethereum, Solidity smart contract, Truffle (local deployment), HTML/CSS/JavaScript templates
- **This reconstruction:** Python 3 standard library only for the runnable core demo (hash-chained ledger), plus a standalone Solidity contract you can compile/deploy with your preferred Ethereum tooling

## Results (as reported)

The report demonstrates a working local prototype through screenshots: contract deployment, GUI home/login screens, adding a new drug, updating tracing details, user signup, and a user view showing current tracing information per drug (for example, sample entries such as Crocin and Dolo 650 with quantity, price, last-update date, and status such as "Production State" or "Logistics! currently drug in shipment process").

No quantitative performance metrics (latency, throughput, gas cost, accuracy) were reported, so none are claimed here.

## Repository structure

```text
.
├── contracts/
│   └── Drug.sol              # Clean Solidity contract: drug registry + tracing history
├── src/
│   ├── traceability.py       # Hash-chained ledger core (add drug, update tracing, verify)
│   └── demo.py               # Runnable end-to-end demo with sample drugs
├── tests/
│   └── test_traceability.py  # Unit tests for the ledger core
├── docs/
│   └── original-report-notes.md
├── requirements.txt
└── .gitignore
```

## How to run

No external dependencies are needed for the demo:

```bash
python3 src/demo.py
python3 -m unittest discover -s tests -v
```

The demo adds sample drugs, appends tracing updates, prints each drug's current status and full history, and verifies the hash chain has not been tampered with.

To use the Solidity contract, compile `contracts/Drug.sol` with Solidity ^0.8.20 (Remix, Hardhat, Foundry, or Truffle) and deploy to a local test chain. Do not deploy this prototype contract to a public network with real data.

## Limitations and future work

- Prototype scope: local chain only; no production identity, access control, or regulatory (e.g. DSCSA/FMD) integration.
- The original design stored records as delimited strings in a single contract value and handled user credentials inside the app; this reconstruction separates drug/tracing records and does not store passwords on-chain. A production system should use proper authentication, role-based permissions, and keep personal data off-chain.
- Future directions named in the report: IoT/AI integration for anomaly detection, QR-code/mobile verification for consumers, standardization and regulatory compliance, stakeholder onboarding, and real-world pilot testing for scalability.

## Project context

- Bachelor's major project, CSE (AI & ML), MLRITM, affiliated to JNTU Hyderabad
- Team project by Thipparthi Nithin Reddy and Chennoju Sathvik, guided by Mrs. Keerthi
- Period: August 2024 – April 2025 (per report certificate)
