# Docs validation

Automated checks for the UPayments API docs. They run on every pull request into `v2.0` and on every push to `v2.0`, which includes edits synced from ReadMe. The workflow is `.github/workflows/docs-validation.yml`.

This folder is under `.github/`, so ReadMe does not sync it and nothing here appears on developers.upayments.com.

## Run the checks locally

From the repository root:

```bash
bash .github/docs-validation/run_all.sh
```

You need Python 3.9+ and Node 22. The code-example check also uses PHP, Ruby, Go and Java when they are installed. Locally, a missing language only gives a warning. In CI, a missing language is an error.

## What is checked

| Check | Script | What fails the run |
| :---- | :----- | :----------------- |
| Broken links | `validate_docs.py` | A link to a `/reference/` page that doesn't exist, an anchor (`#section`) that isn't on the target page, an empty link, or a relative link |
| Broken navigation | `validate_docs.py` | An `_order.yaml` entry with no page, a page that no `_order.yaml` lists, duplicate entries, duplicate page slugs, or a category folder with no `index.md` |
| Missing endpoint documentation | `validate_docs.py` | A public operation with no page, an API page whose `operationId` isn't in the API file, an API page with no **Required Headers** section, or an operation with no summary or description |
| Invalid OpenAPI | `validate_docs.py` and `@readme/cli oas:validate` | Anything ReadMe's own validator rejects, plus unknown schema types, `$ref`s that don't resolve, and `required` fields missing from `properties` |
| Duplicate endpoints | `validate_docs.py` | Two operations with the same `operationId` or the same method and path |
| Missing response examples | `validate_docs.py` | A 2xx response with no example, or an example that doesn't match its schema |
| Missing error documentation | `validate_docs.py` | An operation with no 4xx response |
| Invalid JSON examples | `validate_docs.py` | A `json` code block that doesn't parse, or a request example with a field that isn't a parameter of that endpoint |
| Inconsistent parameter names | `validate_docs.py` | The same parameter spelled two ways (for example `orderId` and `order_id`) is a warning, unless it is an allowed pair in `config.json` |
| Outdated references | `validate_docs.py` | Endpoint URLs that aren't in the API file, URLs without `/api/v1`, old hosts and page slugs, old names such as "HMAC Secret Key" or "multi-vendor", the removed Postman collection, and live keys pasted into a page |
| Code examples | `code_examples.py` | A JavaScript, Python, PHP, Ruby, Go or Bash block that doesn't parse. The six webhook verify functions are also run against the test vector on the signature page: each must return `true` for the vector and `false` for a changed body, and the expected signature in the table must be correct. The request-signing test vectors on HMAC Authentication are recalculated, and the six signing functions on that page are run against them |
| Mermaid diagrams | `mermaid/check_mermaid.mjs` | A diagram the Mermaid parser rejects |

Warnings are printed but don't fail the run.

## Settings: `config.json`

- `operations_documented_on_guide_pages`: operations that are documented on a guide page instead of an API page.
- `example_label_operations`: on a page that shows requests for more than one endpoint, maps a code-block title to the endpoint whose parameters the example is checked against.
- `allowed_endpoint_like_urls`: UPayments URLs that look like API calls but aren't (Dashboard pages, KNET pages).
- `parameter_name_pairs_allowed`: parameter spellings that differ on purpose, such as `track_id` in responses and `trackId` in requests.
- `outdated_patterns`: text that should no longer appear. `prose_only` ignores code; `allow_in` lists pages where the text is still correct.
- `secret_patterns`: key formats that must never appear in a page. The public sandbox keys are excepted.
- `slow_or_partial_code_labels`: code blocks whose title contains one of these words aren't syntax-checked. Add `fragment` to a code-block title for a snippet that isn't meant to parse on its own.
- `known_gaps`: open items that need an answer from engineering. Each one reports as a warning with its reason instead of failing the run. Remove the entry once the docs are fixed, so the check fails again if the gap comes back.

## Code-block titles

Some checks use the code-block title, the text after the language on the opening fence:

- A `json` block with **Response** or **Webhook** in the title isn't checked against the request parameters.
- A `json` block with **fragment** in the title isn't parsed.
- The webhook verify check reads the block titled `Raw webhook body (example)` on the Webhook page.
