"""End-to-end demo using the sample drugs shown in the project report."""

from traceability import DrugTraceabilityLedger


def main() -> None:
    ledger = DrugTraceabilityLedger()

    ledger.add_drug(
        name="Crocin",
        price=30,
        quantity=100,
        description="Used for cold and body pain.",
    )
    ledger.add_drug(
        name="Dolo 650",
        price=40,
        quantity=100,
        description="Used for all types of pain.",
    )

    ledger.update_tracing(
        "Crocin", "Logistics: currently drug in shipment process"
    )

    print("Current tracing details")
    print("-" * 72)
    for row in ledger.view_tracing():
        print(
            f"{row['name']:<10} price={row['price']:<5} qty={row['quantity']:<5} "
            f"updated={row['last_updated']}  status={row['current_tracing_info']}"
        )

    print("\nHistory for Crocin:")
    for event in ledger.drugs["Crocin"].history:
        print(f"  {event.updated_on}  {event.status}")

    print(f"\nBlocks recorded: {len(ledger.chain)}")
    print(f"Chain integrity verified: {ledger.verify_chain()}")


if __name__ == "__main__":
    main()
