# Original report notes

Source: "DRUG TRACEABILITY USING BLOCKCHAIN TECHNOLOGY", bachelor's major
project report, April 2025 (75 pages). Team: Thipparthi Nithin Reddy and
Chennoju Sathvik, guided by Mrs. Keerthi, CSE (AI & ML), MLRITM / JNTU
Hyderabad. Certificate period: August 2024 – April 2025.

## What the report contains

- Abstract and problem definition: counterfeit drugs, lack of transparency,
  data inconsistency, and no real-time tracking in traditional systems.
- Proposed system: Ethereum + smart contracts + decentralized off-chain
  storage, with an architecture diagram naming FDA, supplier, manufacturer,
  distributor, pharmacy, and patient as stakeholders, plus Infura/Web3/
  JSON-RPC APIs and IPFS/Filecoin-style storage.
- Source code chapter: Django views using Web3.py against a local chain at
  `127.0.0.1:9545`, reading a compiled `Drug.json` contract and calling
  `getUser`/`addUser` and `getTracingData`/`setTracingData`. Records were
  stored as `#`-delimited strings, one per line.
- Results chapter: screenshots of Truffle deployment, home/login pages,
  add-drug and update-tracing flows, user signup, and the user tracing
  view with sample drugs (Crocin, Dolo 650). No quantitative metrics.

## What was missing, and how this repo handles it

- No Solidity source, templates, `Drug.json`, migrations, or runnable
  project files were in the report, so the original app cannot be run
  as-is. This repo reconstructs the core logic cleanly instead.
- The original code stored user passwords as plain text inside on-chain
  records and used a hard-coded admin login. That is not reproduced here:
  credentials do not belong on a blockchain. The reconstructed contract
  keeps only drug/tracing data and restricts writes to the owner/admin.
- Tools listed on the report's abstract proforma include some that do not
  appear in the implemented code chapter (e.g. Streamlit, Keras,
  TensorFlow, speech_recognition); they are not claimed as used here.

## Still needed from the author to restore the original

- Original project folder/ZIP (Django app, templates, static files)
- Solidity source and Truffle config/migrations
- Screenshots as image files (for the README)
- Confirmation of each team member's individual contribution
