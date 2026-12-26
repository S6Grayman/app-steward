# Product Direction

## Vision

App Steward is an open-source, easy-to-navigate management application that developers can connect to their own software projects and customize around the work those projects actually require.

It should let an authorized developer or administrator perform recurring edits, audits, analytics review, activity tracking, and maintenance through a clear user interface instead of repeatedly changing raw code, opening a database console, or relying on an AI agent.

## Core promise

**Connect a supported project, define its management workspace, and operate it through understandable, governed UI workflows.**

## Intended users

- developers who want a maintainable administration surface for a project;
- owners of small applications who need safe routine operations without living in the codebase;
- trusted administrators or support operators granted narrower project-defined capabilities;
- open-source adopters who want to customize the tool for their own domain.

## Product model

App Steward provides the reusable shell and governance model. Each connected project provides a versioned adapter and workspace definition describing:

- what the operator may see;
- what may be searched, filtered, audited, or analyzed;
- which updates may be requested;
- how those updates are validated, previewed, authorized, applied, audited, and verified;
- how the interface is named, organized, and branded for that project.

The product should be customizable without pretending all projects share the same records or workflows. Catalog, Media, Accounts, and Operations are starter examples only.

## Ease of use

Ease of use is a primary requirement, not later polish. A successful integration should provide:

- obvious project and environment context;
- navigation based on the connected project's jobs;
- plain-language labels and errors;
- forms and previews instead of source or SQL edits;
- useful connection diagnostics;
- responsive, accessible interaction;
- safe defaults and visible consequences;
- activity history that explains what changed, by whom, and whether verification succeeded.

## Ease of connection

“Connectable to any project” means App Steward offers a documented, reusable integration contract that different projects and technology stacks can implement. It does not mean unrestricted automatic access to an unknown repository, database, deployment, or filesystem.

Connection should become straightforward through versioned contracts, health checks, starter adapters, examples, and clear compatibility errors. Project authority and business rules stay with the connected application.

## DramCircle

DramCircle is the first real design client. Its operator interface should gain a cohesive, DramCircle-appropriate Steward workspace. That private integration will test the public contracts, while DramCircle-specific policy, credentials, accounts, uploads, private content, catalog data, and production configuration remain outside the public App Steward repository.

## Guardrails

- No raw SQL console or unrestricted object browser.
- No requirement to use an AI agent for normal operation.
- No default access to private content merely because an operator is signed in.
- No silent writes: consequential actions use explicit capabilities and appropriate preview, confirmation, audit, and recovery controls.
- No arbitrary executable extensions accepted from untrusted projects.
- No product-specific private data in the public repository.
- No claim of universal compatibility until a project has a tested adapter.

## Near-term product test

The next architecture milestone is not another fixed page. It is proving that two synthetic projects can declare meaningfully different navigation and management capabilities through the same public core, followed by a private DramCircle workspace that uses those seams without leaking DramCircle data into the repository.
