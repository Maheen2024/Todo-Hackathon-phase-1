# Research: In-Memory Todo Console App

**Date**: 2025-12-30
**Feature**: 001-in-memory-todo

## Technical Decisions Requiring Resolution

### Decision 1: Programming Language

**Question**: Which programming language should be used for the CLI application?

| Option | Language | Stdlib Only | Compiled | Learning Curve | Ecosystem |
|--------|----------|-------------|----------|----------------|-----------|
| A | Python 3.11+ | Yes (argparse/cmd) | No (interpreted) | Low | Extensive |
| B | Rust 1.75+ | Yes | Yes (static binary) | High | Growing |
| C | Go 1.21+ | Yes | Yes (single binary) | Low-Medium | Mature |
| D | Node.js 20+ | No (packages needed) | No (runtime required) | Low | Extensive |

**Recommendation**: Python 3.11+ for Phase I
- Reason: Lowest barrier to entry, excellent stdlib support for CLI, readable code
- Alternative: Go 1.21+ if single binary distribution is preferred

### Decision 2: Testing Framework

**Question**: Which testing approach should be used?

| Option | Framework | Stdlib | Fit for CLI |
|--------|-----------|--------|-------------|
| A | pytest | No | Excellent (rich features) |
| B | unittest | Yes | Good (stdlib) |
| C | cargo test | Yes (Rust) | Excellent (Rust) |
| D | go test | Yes (Go) | Excellent (Go) |

**Recommendation**: Use stdlib testing if available, pytest otherwise
- Python: unittest (stdlib) sufficient for Phase I
- pytest if more advanced fixtures needed

### Decision 3: CLI Interaction Model

**Question**: How should users interact with the application?

| Option | Style | Examples | Fit for Todo |
|--------|-------|----------|--------------|
| A | Menu-driven | Print numbered options, user selects | Simple, guided |
| B | Command-based | `todo add "title" "desc"` | Flexible, power user |
| C | Interactive prompt | `>` then enter commands | Like Python REPL |

**Recommendation**: Menu-driven for Phase I
- Reason: Clear guidance for users, easier validation, matches "system must guide the user" requirement

## Best Practices Identified

### CLI Application Structure

1. **Entry Point**: Single `main.py` or equivalent that initializes components
2. **Separation of Concerns**: CLI logic separate from business logic
3. **Error Handling**: Graceful degradation with helpful messages
4. **Input Validation**: Validate early, provide clear feedback

### In-Memory State Management

1. **Task ID Generation**: Sequential integer (1, 2, 3...) starting from 1
2. **Collection Type**: Dictionary/hash map for O(1) lookups by ID
3. **State Lifetime**: Lifetime of process only

### Error Handling Patterns

1. **Task Not Found**: "Error: Task with ID X not found"
2. **Invalid Input**: "Error: Title cannot be empty"
3. **Operation Success**: "Task created successfully (ID: X)"

## Research Questions Resolved

| Question | Resolution |
|----------|------------|
| Language selection needed? | Yes - architect must choose |
| Testing framework needed? | Yes - depends on language |
| Interaction model needed? | Yes - menu-driven recommended |
| External dependencies? | Not required for Phase I core functionality |

## Next Steps

Await architect decision on:
1. Programming language (Python/Rust/Go/Node.js)
2. Testing approach (stdlib vs framework)
3. Confirmation of menu-driven interaction model

Once decisions are made, proceed to Phase 1: data-model.md and contracts/
