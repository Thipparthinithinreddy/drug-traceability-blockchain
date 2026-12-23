// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title Drug Traceability
/// @notice Clean reconstruction of the smart contract described in the
/// bachelor's project report. The original contract stored user and
/// drug-tracing records and was called from Django via Web3.py
/// (getUser/addUser, getTracingData/setTracingData). This version keeps
/// the same responsibilities -- a drug registry plus append-only tracing
/// history -- with structured records and events, and deliberately does
/// not store user passwords on-chain.
contract Drug {
    struct TraceEvent {
        string status;
        string note;
        uint256 updatedAt;
    }

    struct DrugRecord {
        string name;
        uint256 price;
        uint256 quantity;
        string description;
        string image;
        bool exists;
    }

    address public owner;
    mapping(string => DrugRecord) private drugs;
    mapping(string => TraceEvent[]) private history;
    string[] private drugNames;

    event DrugAdded(string name, uint256 price, uint256 quantity);
    event TracingUpdated(string name, string status, uint256 updatedAt);

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner (admin) can do this");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    function addDrug(
        string calldata name,
        uint256 price,
        uint256 quantity,
        string calldata description,
        string calldata image
    ) external onlyOwner {
        require(!drugs[name].exists, "Drug already exists");
        drugs[name] = DrugRecord(name, price, quantity, description, image, true);
        drugNames.push(name);
        history[name].push(TraceEvent("Production State", "", block.timestamp));
        emit DrugAdded(name, price, quantity);
    }

    function updateTracing(
        string calldata name,
        string calldata status,
        string calldata note
    ) external onlyOwner {
        require(drugs[name].exists, "Unknown drug");
        history[name].push(TraceEvent(status, note, block.timestamp));
        emit TracingUpdated(name, status, block.timestamp);
    }

    function getDrug(string calldata name)
        external
        view
        returns (DrugRecord memory record, TraceEvent memory latest)
    {
        require(drugs[name].exists, "Unknown drug");
        record = drugs[name];
        latest = history[name][history[name].length - 1];
    }

    function getHistory(string calldata name)
        external
        view
        returns (TraceEvent[] memory)
    {
        require(drugs[name].exists, "Unknown drug");
        return history[name];
    }

    function getDrugNames() external view returns (string[] memory) {
        return drugNames;
    }
}
