---
name: nnwork-dingtalk-branding
description: Audit and align web frontend copy with the 新网办公（NNwork）brand when the underlying integration still uses DingTalk APIs, SDKs, identifiers, routes, or protocols. Use for NNwork UI naming migrations and regressions; do not use to rename backend contracts or replace DingTalk as the technical provider.
---

# NNwork DingTalk Branding

Present the employee-facing product as “新网办公” while preserving the DingTalk names required by the underlying platform.

## Workflow

1. Read the target repository instructions and identify its frontend entrypoints, generated pages, cache-version mechanism, and static contract tests.
2. Run `scripts/audit_frontend_brand.py <frontend-root>` to inventory the legacy brand. Treat the output as an audit list, not an authorization to perform a global replacement.
3. Classify every hit:
   - Replace user-visible titles, buttons, help text, placeholders, validation text, dialogs, accessibility labels, and frontend fallbacks with “新网办公”.
   - Preserve API hosts, SDK names, routes, URI schemes, provider values, environment variables, function/class names, database fields, persisted values, and asset filenames containing `DingTalk` or `dingtalk`.
   - Keep historical records and screenshots unchanged unless the user explicitly includes them.
4. Add a concise comment at each important integration boundary. State that “新网办公（NNwork）” is the UI brand and the implementation still uses 钉钉开放平台, so technical identifiers must retain their original names.
5. Update frontend cache versions and static contract tests when the repository requires them. Do not introduce runtime string-replacement logic to mask backend copy.
6. Run syntax checks for every changed frontend file, relevant tests, the repository's normal verification command, and the audit script again. Report any remaining legacy-brand hits and why each is allowed.

Read [references/terminology.md](references/terminology.md) before editing when a hit mixes user copy with platform terminology such as UserID, unionId, JSAPI, or provider values.

## Boundaries

- Brand wording changes do not authorize API, schema, identity, permission, notification, deployment, or production-data changes.
- Do not rename technical contracts merely to eliminate search results.
- If backend-generated text remains visible but backend changes are out of scope, report that limitation instead of adding frontend interception logic.
- Keep the change minimal and preserve the target repository's existing language and encoding.
