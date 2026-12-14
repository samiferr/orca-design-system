---
sessionId: session-261213-194843-ld0g
---

# Requirements

### Scope
Apply to every catalogue primitive outside the `foundations` (Base styles) category, including Heading and Page subtitle. Preserve Base styles, non-primitive pages, site navigation, metadata, and existing working-tree changes.

### Page behavior
- Show exactly four top-level content sections: Example, Definition, Best practices, References. Remove Principles, Guide items, Related elements and all other top-level content sections.
- Retain every existing example and its interactive Preview/Code tabs under the single Example heading.
- Rewrite guidance as one compact, clear, exhaustive list covering when to use or avoid the primitive, implementation, accessibility and important states.
- Keep References visible; put its exhaustive, described reference table inside a native, collapsed-by-default disclosure. Include applicable values, theme and density variants.
- Keep previous/next links in full sidebar order, including Base styles; the first page links back to Primitives and the last has no next link.

# Technical Design

### Approach
Use the selected separate shared template for non-Base style primitives. `orca/views.py` routes them to `orca/docs/primitive-standard.html`, extending `orca/docs/primitive.html`; foundation and non-primitive routes stay unchanged. Adapt the existing Heading and Page subtitle overrides to the shared contract without discarding their existing guidance or reference coverage.

Override the example block to wrap all examples in one Example section. Adapt `orca/docs/_element_example.html` with an opt-in nested heading mode, preserving existing behavior elsewhere, individual example names, tab IDs, code, preview output and JS hooks. Reuse the definition and `orca/docs/_primitive_pager.html`; `_primitive_neighbors` already follows catalogue sidebar order.

Audit every in-scope catalogue entry against its authoritative implementation in `orca/static/orca/css/`, template tags and icon definitions. Correct missing supported classes, variants and directly used tokens in `orca/catalogue/`; keep reference names sourced there rather than maintaining a parallel page-specific inventory. Add missing per-reference descriptions or non-class APIs to the canonical catalogue data as needed. Derive compact practices from audited catalogue/about guidance, consolidating duplicates without losing accessibility or behavioral constraints. Synchronize only affected generated `docs/primitives/*.md` and `docs/catalogue.json` records, preserving unrelated existing changes.

Build reference rows in `orca/views.py` from the audited catalogue, `orca/tokens.py`, computed brand values, and relevant tag/icon registries. Cover direct component tokens and supported variants, not unrelated example-wrapper styles or recursively expanded token dependencies. Handle scales, semantic and brand tokens, raw palette/chart values and non-token APIs where applicable; do not silently drop unresolved names. Display meaningful descriptions and applicable light/dark or comfortable/dense values, with an explicit not-applicable value when appropriate. Render the table using existing ORCA accordion and table styles with scoped headers.

### Files
- Add `orca/templates/orca/docs/primitive-standard.html`.
- Update `orca/views.py`, `orca/templates/orca/docs/_element_example.html`, `heading.html` and `page-subtitle.html`.
- Audit relevant primitive modules in `orca/catalogue/`, their canonical guidance in `orca/data/about/`, and affected generated catalogue documentation.
- Update `tests/test_orca.py` and relevant catalogue tests.

### Data flow
```mermaid
graph LR
C[Primitive catalogue] --> V[Documentation view]
T[Tokens and brand] --> V
I[Icon and tag registries] --> V
V --> P[Shared primitive template]
P --> E[Existing example tabs]
P --> R[Collapsed reference table]
P --> N[Primitive pager]
```

# Testing

### Validation
- Iterate over every non-foundation primitive and assert exactly the four ordered top-level headings, one practices list without subheadings, visible References heading and initially closed native disclosure.
- Check every original example remains present with unique, linked tab and panel IDs and correct initial selection; exercise single- and multi-example pages.
- Independently audit catalogue coverage against component CSS and relevant tag/icon definitions, including missing variants; assert reference descriptions and authoritative token values, including custom brand settings and theme/density variants. Test unresolved references rather than accepting silent omission.
- Verify previous/next links for every primitive including category boundaries and first/last pages. Check metadata, sidebar, Base style pages and representative simple, complex and template pages remain unchanged.
- Update old Heading and Page subtitle assertions to the new shared contract. Run relevant catalogue and documentation tests and `orca_lint` on ORCA templates; address failures.

# Delivery Steps

### ✓ Step 1: Introduce the shared primitive section layout
Every in-scope primitive renders the four ordered top-level sections with all existing examples and the sidebar-order pager.

- Route non-foundation primitives through the separate shared template, retaining Base style and non-primitive routing.
- Group multiple examples under one heading using the existing preview/code partial and an opt-in nested heading mode.
- Integrate Heading and Page subtitle with the shared layout while retaining metadata and pager behavior.
- Update section-order, example-tab, navigation and unaffected-page tests.

### ✓ Step 2: Rewrite primitive guidance as compact lists
Every in-scope primitive has one concise, comprehensive Best practices list.

- Audit catalogue and `orca/data/about/` guidance for each primitive, including correct usage, exclusions, accessibility and interaction states.
- Consolidate duplicate or conflicting statements into clear canonical guidance and render one list without subheadings.
- Preserve the established Heading and Page subtitle guidance where still applicable.
- Add coverage for list structure and representative page-specific guidance.

### ✓ Step 3: Complete canonical primitive reference data
The catalogue accounts for supported primitive classes, variants, direct tokens and applicable non-class APIs.

- Audit primitive implementations in ORCA CSS, template tags and icon registries against catalogue entries, and correct missing or incomplete canonical definitions.
- Add per-reference usage descriptions where existing catalogue data does not supply them.
- Synchronize affected generated Markdown and catalogue JSON without overwriting unrelated work.
- Add independent coverage checks for missing variants, token names and special icon or tag APIs.

### ✓ Step 4: Render and validate accessible reference disclosures
Every in-scope primitive exposes a complete authoritative reference table in a closed-by-default disclosure.

- Build rows from catalogue definitions, token scales, semantic and brand values, and applicable registries, explicitly handling unsupported or unresolved references.
- Render descriptions and applicable light/dark or comfortable/dense values in a scoped ORCA table inside native `details`.
- Test reference completeness, values, custom brand settings and disclosure accessibility for all relevant pages.
- Run the relevant documentation and catalogue tests and ORCA template lint, addressing any regressions.