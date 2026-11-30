# RateFreak documentation site

Approved direction: a separate local repository at `~/documents/repos/ratefreak-docs`.
The user delegated the framework and remaining implementation decisions.

## Intent and scope

Help self-hosters install and maintain RateFreak and contributors understand its
development environment and architecture. Use existing project documentation as
the source; preserve limitations and dated evidence. Build with Astro Starlight,
Markdown, static search and native responsive navigation. Match the established
RateFreak paper/ink/red light palette and blue dark accent. No application code
changes, hosted account, GitHub repository or deployment are required.

## Approaches

Starlight is the selected framework: content-first static output with navigation,
code highlighting and Pagefind search. Docusaurus was considered for integrated
versioned documentation, but separate version trees are unnecessary for this
initial current-guidance site. A custom Astro theme adds maintenance without
helping readers complete their tasks.

## Structure and ownership

Use an overview and onboarding page, self-hosting, configuration, operations,
development, architecture decisions and releases. Keep dated verification and
compliance records in the application repository and link to their exact source
revision. Imported pages are committed snapshots, independent of the sibling
application checkout at build time. Provide an explicit refresh command, source
manifest and revision metadata. Hand-authored overview pages remain independent.

## Verification

Check Astro types and content, build production output including the search index,
validate local links and anchors, and inspect representative desktop/mobile pages
in both themes when browser tooling is available. Initialize independent Git on
main, retaining an initial commit after verification. Do not configure a remote.
