# Blue Line data

- The authored ledger records the claims and their scope. [Claim ledger](../../data/claim_ledger.yaml)
- The [formalism ledger](../../data/formalism_claim_ledger.json) uses schema
  `blue_line.formalism-claim-ledger/1.0`. The
  [generator](../../src/blue_line/ledger.py) copies authored commitment titles,
  wire descriptions and figure descriptions from package definitions. It also
  emits registry entries, the verdict vocabularies and the registry and ledger
  digests. The ledger digest covers the sorted JSON payload excluding the
  `ledger_digest` field. The resulting file is written as indented
  JSON with sorted keys and a final newline. Regenerate the ledger and
  manuscript variables with `uv run python scripts/gen_formalism_ledger.py`.
- The worked and same-subject declarations supply inputs for the example
  generator. The contexts supply the subject IDs, review dates and source
  references. [Declarations](../../data/declared_files/) · [Contexts](../../data/example_contexts.json)
- The example generator writes three kinds of artifacts for each authored
  declaration: [envelopes](../../data/envelopes/), [replay reports](../../data/reports/)
  and [report bindings](../../data/report_bindings/). Edit the declarations and
  contexts to change the inputs, then regenerate those outputs.
- The binding declaration records the proposed `LineEntry` fields for the
  Line Set. [Binding declaration](../../data/binding_declaration.json)
