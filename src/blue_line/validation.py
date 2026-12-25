"""Shared registry shape and optional canonical policy checks; no care is verified."""

from __future__ import annotations

from .enums import CommitmentKind
from .records import Commitment
from .registry import COMMITMENT_TAG_VOCABULARY


def registry_shape_error(commitments: tuple[Commitment, ...]) -> str | None:
    if not isinstance(commitments, tuple):
        return "commitment registry must be a tuple"
    seen: set[str] = set()
    for index, commitment in enumerate(commitments):
        if not isinstance(commitment, Commitment):
            return f"commitment registry entry {index} is not a Commitment record"
        if any(
            not isinstance(v, str) or not v.strip()
            for v in (commitment.id, commitment.title, commitment.wire)
        ):
            return f"commitment registry entry {index} has blank or non-text fields"
        if commitment.id != commitment.id.strip():
            return f"commitment registry entry {index} has a noncanonical id"
        if commitment.id in seen:
            return f"commitment registry contains duplicate id '{commitment.id}'"
        seen.add(commitment.id)
        if (
            not isinstance(commitment.tags, frozenset)
            or not commitment.tags
            or any(not isinstance(t, str) or not t.strip() for t in commitment.tags)
        ):
            return f"commitment '{commitment.id}' has malformed tags"
        if not commitment.tags <= COMMITMENT_TAG_VOCABULARY:
            return f"commitment '{commitment.id}' has unsupported tags: {sorted(commitment.tags - COMMITMENT_TAG_VOCABULARY)}"
        signals = commitment.required_signals
        if (
            not isinstance(signals, tuple)
            or not signals
            or any(not isinstance(s, str) or not s.strip() for s in signals)
        ):
            return f"commitment '{commitment.id}' has malformed required signals"
        if any(s != s.strip().lower() for s in signals) or len(set(signals)) != len(
            signals
        ):
            return (
                f"commitment '{commitment.id}' requires unique canonical signal labels"
            )
        if not isinstance(commitment.kind, CommitmentKind):
            return f"commitment '{commitment.id}' has an invalid kind"
    return None


def _distinct_ids_check(commitments: tuple[Commitment, ...]) -> tuple[bool, str]:
    if not isinstance(commitments, tuple):
        return False, "commitment registry must be a tuple"
    seen: set[str] = set()
    for index, commitment in enumerate(commitments):
        if not isinstance(commitment, Commitment):
            return (
                False,
                f"commitment registry entry {index} is not a Commitment record",
            )
        identifier = commitment.id
        if not isinstance(identifier, str) or not identifier.strip():
            return (
                False,
                f"commitment registry entry {index} has a blank or non-text id",
            )
        if identifier in seen:
            return False, f"commitment registry contains duplicate id '{identifier}'"
        seen.add(identifier)
    return True, ""


def validate_registry(
    commitments: tuple[Commitment, ...],
    *,
    canonical: bool = False,
) -> tuple[tuple[str, bool, str], ...]:
    """Universal rules apply to all registries; size and kind policy are opt-in."""
    error = registry_shape_error(commitments)
    shape_ok = error is None
    results = [("registry_shape", shape_ok, error or "")]
    distinct_ok, distinct_detail = _distinct_ids_check(commitments)
    if not shape_ok and distinct_ok:
        results.append(
            (
                "distinct_commitment_ids",
                False,
                f"blocked by registry shape error: {error}",
            )
        )
    else:
        results.append(("distinct_commitment_ids", distinct_ok, distinct_detail))
    if canonical:
        if shape_ok:
            results.append(
                (
                    "min_registry_size",
                    len(commitments) >= 6,
                    f"{len(commitments)} entries",
                )
            )
            kinds = sorted({c.kind.value for c in commitments})
            results.append(("kind_coverage", len(kinds) >= 3, f"kinds: {kinds}"))
        else:
            blocked = f"blocked by registry shape error: {error}"
            results.append(("min_registry_size", False, blocked))
            results.append(("kind_coverage", False, blocked))
    return tuple(results)
