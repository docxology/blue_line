# Blue Line data

- The authored ledger records the claims and their scope. [Claim ledger](../../data/claim_ledger.yaml)
- The formalism ledger derives from the runtime registry and figure specs.
  Regenerate it with `uv run python scripts/gen_formalism_ledger.py`. [Formalism ledger](../../data/formalism_claim_ledger.json)
- The worked and same-subject declarations supply inputs for the example
  generator. The contexts supply the subject IDs, review dates and source
  references. [Declarations](../../data/declared_files/) · [Contexts](../../data/example_contexts.json)
- The example generator derives prepared witness envelopes, replay reports
  and report bindings from those inputs. [Envelopes](../../data/envelopes/) · [Reports](../../data/reports/) · [Bindings](../../data/report_bindings/)
- The binding declaration records the proposed `LineEntry` fields for the
  Line Set. [Binding declaration](../../data/binding_declaration.json)
