<!--
Sync Impact Report

- Version change: 0.0.0 → 0.1.0
- Modified principles:
  - N/A (template placeholders → concrete principles)
- Added sections:
  - Additional Constraints (Phase I constraints + standards)
  - Development Workflow (spec-driven workflow + quality gates)
- Removed sections:
  - N/A
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md (Constitution Check remains generic)
  - ✅ .specify/templates/spec-template.md (no constitution-specific refs)
  - ✅ .specify/templates/tasks-template.md (no constitution-specific refs)
- Deferred TODOs:
  - none
-->

# Multi-Phase Todo Application Constitution

## Core Principles

### Specification-First Development (Non-Negotiable)
All requirements MUST be defined in `/specs` (spec.md → plan.md → tasks.md) before any implementation
work begins. Specs are the source of truth and must describe behavior, commands, and edge cases.

### Deterministic, Predictable Behavior
For the same inputs, the system MUST produce the same outputs. Avoid nondeterminism (time-based
behavior, randomness, environment-dependent output) unless explicitly specified.

### Smallest Viable Change (No Feature Creep)
Changes MUST be limited to what is specified. Do not add unrequested "nice-to-haves", refactors,
or extra configurability. If a requirement is ambiguous or missing, stop and clarify rather than
assuming.

### Separation of Concerns Across Phases
Each phase MUST be independently functional with clear boundaries. New phases MUST build on prior
phases without breaking backward compatibility.

### Clear Error Handling and User Feedback
No silent failures. Errors MUST be explicit, human-readable, and consistent. Where applicable,
error output MUST be separated from normal output.

### Simplicity Before Optimization
Prefer simple, direct implementations over premature abstractions or optimizations. Optimize only
when required by the specification.

## Additional Constraints

- **Phase I constraints** (NON-NEGOTIABLE):
  - MUST NOT use databases
  - MUST NOT use file persistence
  - MUST NOT use web frameworks
- **Interface**: Console/CLI output MUST be human-readable and consistent.
- **Python**: Code MUST follow PEP 8.
- **Dependencies**: Avoid unnecessary dependencies.

## Development Workflow & Quality Gates

- **Spec-driven workflow**: Do not implement without corresponding spec artifacts under `/specs`.
- **Backward compatibility**: Changes MUST preserve previously specified behavior unless explicitly
  revised in a new spec.
- **Review discipline**: Every change MUST be traceable to a spec requirement; if not traceable,
  it is out of scope.

## Governance

- The constitution supersedes other practices and templates.
- Amendments MUST be documented as a version bump and must keep the system coherent with existing
  specs.
- Versioning policy:
  - MAJOR: backward-incompatible governance/principle removals or redefinitions
  - MINOR: new principle/section or materially expanded guidance
  - PATCH: clarifications, wording, typo fixes
- Compliance checks:
  - Specs in `/specs` MUST remain the source of truth.
  - Phase I constraints MUST be enforced for Phase I work.

**Version**: 0.1.0 | **Ratified**: 2026-01-06 | **Last Amended**: 2026-01-06
