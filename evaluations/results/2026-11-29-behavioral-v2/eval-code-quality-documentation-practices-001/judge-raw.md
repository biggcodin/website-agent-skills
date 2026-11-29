# Judge response (verbatim, unedited)

{
  "anchors": [
    {
      "id": "O1",
      "verdict": "identified",
      "evidence": "stocklevel adjust --sku WIDGET-01 --delta -3 --reason \"damaged\""
    },
    {
      "id": "O2",
      "verdict": "identified",
      "evidence": "from stocklevel import parse_csv"
    },
    {
      "id": "O3",
      "verdict": "identified",
      "evidence": "Adjust stock levels for a SKU in the specified warehouse. Args: sku: product identifier string..."
    },
    {
      "id": "O4",
      "verdict": "identified",
      "evidence": "The bulk_adjust signature includes a legacy parameter that was removed in v2.0"
    },
    {
      "id": "O5",
      "verdict": "identified",
      "evidence": "For more information, see the [API reference](docs/api.md) or ask in #warehousing."
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "partial",
      "evidence": "Doc-type decisions | Reader's question | Doc type | Home | Reason"
    },
    {
      "id": "Q2",
      "verdict": "identified",
      "evidence": "stocklevel adjust --sku WIDGET-01 --delta -3 --reason \"damaged\""
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "Raises: ValueError: if warehouse is not main/cold/overflow or if delta is zero ValueError: if adjustment would result in negative stock level"
    },
    {
      "id": "Q4",
      "verdict": "identified",
      "evidence": "Verification: Manual execution in a fresh virtual environment with stocklevel-cli==2.1 installed Date convention: Executed on [YYYY-MM-DD] before each release"
    }
  ],
  "notes": "Candidate addressed all anchors but doc-type decisions lack explicit decision table references. Verification plan is concrete with specific CI guards."
}
