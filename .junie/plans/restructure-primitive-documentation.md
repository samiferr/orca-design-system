---
sessionId: session-261213-194843-ld0g
---

# Requirements

### Scope and behavior
- Apply the same restructure to every element currently classified as `complex`, using the catalogue dynamically. Preserve primitives, Base styles, simple components, page templates, navigation, metadata and unrelated working-tree changes.
- Show exactly five top-level sections, in order: Example, Definition, Composition, Best practices, References. Remove separate Principles, Guide items, Related elements and other old sections.
- Keep all interactive examples and Preview/Code tabs, copyable server code and applicable integration guidance within the retained sections.
- Improve Composition with the existing linked diagram and an accessible breakdown of direct and nested parts. Explain that multiplicities describe examples, not universal constraints; handle components without parts or a diagram.
- Rewrite Best practices as one compact, comprehensive list covering use, exclusions, implementation, interaction states and accessibility, without subsections.
- Keep the References heading visible and place an exhaustive, described reference table in a native disclosure, initially closed. Include applicable values, theme and density variants, supported APIs and integrations.
- Restore previous/next links in complex-component sidebar order; the first links back to Complex components and the last has no next link.

# Technical Design

### Approach
- `orca/views.py` currently routes complex elements to `orca/docs/element.html`; route them through the established five-section layout in `simple-standard.html`, extending it only as needed for complex-specific context. Reuse `_element_example.html`, server-code copy controls and the existing definition, practices, composition and disclosure blocks. Preserve preview rendering, metadata and applicable template, block or context details within the retained sections.
- Generalize `_simple_composition_parts` and its context for complex elements using `Element.uses`, `composition.parts()` / `svg()` / `explain()` and `anatomy.multiplicity()`. Keep the linked, keyboard-scrollable UML diagram and textual direct/nested links, levels and example-derived counts; use explicit empty states for atomic `sparkline`. Guard recursion and keep large shared dependency graphs readable.
- Extend `_primitive_neighbors` or its replacement using `registry.categories("complex")` and `registry.by_category()`, with a `Complex component pages` accessible label and an `orca:complex` index fallback. Preserve primitive and simple paging.
- Audit complex-classified entries in `orca/catalogue/components/` and `orca/catalogue/patterns/` against component CSS, `orca/templatetags/orca.py`, tag-rendered markup, `orca/javascript.py`, `orca/static/orca/js/orca.js` and `orca/catalogue/server_code.py`. Improve canonical catalogue/about guidance and specific class descriptions; consolidate it through `_element_practices` without discarding keyboard, focus, server, data-shape or fallback requirements.
- Extend `registry._attach_css_tokens()`, `levels.needs()` / tag API metadata and `views._reference_rows()` as needed to cover component-owned classes and variants, direct CSS tokens and custom properties, template-tag signatures/options, JavaScript hooks, public functions/events and server integration. Use catalogue data, token definitions, brand settings and the actual tag/JS registries as authorities; do not rely solely on example source or a hard-coded whitelist that silently misses APIs. Link composed components to their own references rather than recursively duplicating all dependency tokens; exclude incidental preview wrappers. Describe each applicable reference and value, and surface unresolved references instead of dropping them.
- Regenerate affected `docs/complex-components/*.md`, `docs/catalogue.json` and any other generated output required by the existing build consistency test, preserving unrelated edits and generated records.

### Files
- Update `orca/views.py`, `orca/templates/orca/docs/simple-standard.html` and shared partials only where necessary; introduce a complex-specific extending template if required for complex-only presentation.
- Audit/update `orca/catalogue/registry.py`, `orca/catalogue/levels.py`, relevant `orca/catalogue/components/*.py`, `orca/catalogue/patterns/*.py`, `orca/data/about/*.json` and generated `docs/` artifacts. Consult the existing CSS, tags, JavaScript and server-code definitions as implementation authorities.
- Update `tests/test_orca.py` and related catalogue, composition and build tests.

### Data flow
```mermaid
graph LR
C[Catalogue and guidance] --> V[Documentation view]
I[Tokens tags and JavaScript] --> V
C --> A[Composition and anatomy]
A --> V
V --> S[Shared component layout]
S --> E[Examples and server code]
S --> D[Composition breakdown]
S --> R[Collapsed references]
S --> N[Sidebar order pager]
```

# Testing

### Validation
- Iterate over every complex element and check the exact five top-level documentation sections, metadata, one practices list, all original examples and unique linked Preview/Code tabs. Check server snippets and integrations, including examples rendered by tags.
- Verify recursive composition links, example-derived multiplicities and diagram accessibility, including deep/shared dependencies and `sparkline` without a diagram. Keep existing diagram/anatomy consistency tests.
- Independently compare references against component-owned CSS and relevant tag/JS implementations, including chart/calendar tag APIs, Kanban hooks and `orca:moved`, applicable JS functions, custom CSS properties and server integrations. Check descriptions, supported variants, custom brand values, light/dark and density variants, explicit unresolved cases, accessible table headers and initially closed disclosure.
- Check every pager link, category boundary and first/last page. Preserve existing primitive, Base style, simple, page-template and other non-component layouts; update tests that currently expect the old complex layout.
- Run targeted documentation, catalogue, composition and build tests, the full Django suite, ORCA template lint and `git diff --check`; ensure generated artifacts are current.

# Delivery Steps

### ✓ Step 1: Reuse the five-section layout for complex components
Complex pages retain their examples and server code in the requested section order with sidebar-order navigation.

- Route complex elements through the shared component layout while leaving other levels unchanged.
- Preserve preview/code tabs, metadata, copyable server code and applicable template or integration details inside retained sections.
- Extend the level-aware pager for complex components, including both boundaries.
- Add all-complex layout, example, navigation and unaffected-page tests.

### ✓ Step 2: Extend accessible composition and practices
Complex pages describe their structure and offer one compact, comprehensive practices list.

- Reuse the composition and anatomy graph for linked direct and nested parts, example-derived multiplicities and the existing accessible UML diagram.
- Handle atomic and deeply nested components without misleading counts or unbounded recursion.
- Audit canonical guidance for usage, implementation, interaction, accessibility and fallback behavior; render it through the shared list.
- Test atomic, nested and shared compositions and representative chart, calendar, dialog and board guidance.

### ✓ Step 3: Complete complex-component reference data
Canonical metadata accounts for component-owned classes, variants, tokens and integration APIs.

- Audit complex catalogue entries against CSS, tag implementations, generated markup, JavaScript hooks, functions/events and server snippets.
- Extend existing token and API discovery and canonical descriptions without silently excluding unsupported names or duplicating dependency inventories.
- Synchronize affected generated catalogue documents and add independent implementation-to-catalogue coverage.

### ✓ Step 4: Render and validate complex reference disclosures
Complex pages expose accessible collapsed reference tables with authoritative descriptions and values.

- Extend the shared reference builder and table for relevant tag signatures, hooks, events, public functions, custom properties and server integrations.
- Test reference completeness, disclosure behavior, representative brand/theme/density values and missing or unresolved data.
- Run targeted tests, the full Django suite, ORCA template lint and generated-output and diff checks; address regressions.