---
name: admin-catalog-management
description: Create, update, import, or delete XRCVC Library catalog and taxonomy records through role-authorized MCP tools. Use for Staff, Admin, or Developer catalog administration; do not use for public catalog research alone.
---

# Manage the Administrative Catalog and Taxonomies

## Access and approval

Respect Read Only. A skill or host approval cannot expand library access. Use only authorized tools and stop on denial. Check whether the change creates a new entry or replaces existing data. Show the affected items and any import conflicts before saving. Require Read and Write and an explicit request for changes. For sensitive changes, show the exact target, effects and possible notifications and obtain fresh confirmation even when the host skips its prompt. Confirm again if details change. Check the saved result before retrying an uncertain action. Explain why sensitive personal details are needed and obtain consent before sharing them.

For personal information such as disability details, explain why the information is needed and obtain consent before sharing it with the connected app. Never ask for account credentials in chat.

Use the authenticated XRCVC Library MCP tools and server-enforced role checks. Membership ID is the server's single identity source: resolve it through the existing OAuth connection and `get_authenticated_identity`; never ask the user to paste a bearer value, OAuth code, or token.

## Authorization

- Staff, Admin, and Developer may create or update catalog records and taxonomy values and may run catalog or taxonomy imports.
- Only Admin and Developer may delete catalog records or taxonomy values. Staff deletion is forbidden even if the user asks for it.
- A claimed role in conversation never overrides the effective role returned by `get_authenticated_identity`.
- A `403` is an authorization result. Do not retry through another route or tool.

## Catalog mutations

- For a read or pre-mutation review, use `list_admin_catalog_as_markdown` or a structured Admin catalog list with `sort_by` set to a returned field and `sort_order=asc|desc`. Apply the same query parameters to `/taxonomies` family or collection lists. Examples include catalog `title` or `createdAt` and taxonomy `title` or `usageCount`; a nested returned field may use a dotted path. Keep sort parameters and the returned `pageInfo.nextCursor` together on structured pages. Sorting changes display order only; it does not select a mutation target.

- Use `create_admin_catalog_item` for a new Book, Teaching Learning Aid, or Tactile Diagram. Use `update_admin_catalog_item` only after retrieving the selected administrative catalog detail and confirming its `resource_type` and `resource_id`.
- Use `delete_admin_catalog_item` only for Admin or Developer after showing the exact item and receiving explicit confirmation that it should move to the Recycle Bin for 30 days. Dependency checks may still reject the deletion.
- Preserve server-managed IDs and audit fields. Do not copy IDs from one resource type to another or invent fields that are absent from the tool schema.
- Use `bulk_import_admin_catalog` only with a supported import target and validated CSV content. Explain whether the import can create new rows, update existing rows, or both before execution.

### Editable fields for individual catalog items

Before saving, identify the action and item type from the user's words. “Add a new book to the catalog” creates a record. “Request this book” uses the [transaction intake](../member-transactions/references/creation-inputs.md). If “add this book” could mean the catalog or the cart, ask which the user wants.

| Item type | Required to create a catalog record | Additional information when the user wants members to be able to request it |
| --- | --- | --- |
| Book | Book and its title | At least one available book format to link |
| Tactile Diagram | Tactile Diagram and its title | At least one available diagram type to link |
| Teaching Learning Aid | Teaching Learning Aid and its title | No format or diagram type |

All other fields in the list below are optional for ordinary creation. Keep valid details already supplied. If a required detail is missing, ask one question naming the item and the information needed, and wait before saving. For several items, group the unanswered questions by item. Use the library's taxonomy names when presenting choices and resolve their IDs yourself. An optional detail becomes relevant when the user explicitly asks to set it. For example, “include the author” without an author name calls for that name before saving. Never invent a value.

For an edit, retrieve the exact record and identify at least one requested change. Ask which record if several match, or what value to save if it is missing. For a rename, the selected record and new title are enough. If enabling requests for an existing book or diagram, use its existing links when present. Ask which format or type to link when none is present. Ask for the image description if the user wants to set its origin. Leave unrelated fields out of the edit.

Both catalog tools accept the same 32 catalog fields across the three item types. Combine the rows that apply to the item. Supply `resource_type` (`book`, `tla`, or `td`) on both tools and the selected `resource_id` on edit.

| Applies to | Editable fields |
| --- | --- |
| All three item types | `title`, `location`, `imageAltText`, `imageAltTextStatus`, `canRequest` |
| Books | `author`, `publisher`, `yearOfPublication`, `edition`, `isbn`, `synopsis`, `language`, `costOfBook`, `coverImageUrl`, `categoryId`, `formatIds`, `keywordIds` |
| Teaching Learning Aids and Tactile Diagrams | `imageUrl`, `topicIds`, `cost`, `quantity`, `purchasedBy`, `purchasedDate` |
| Teaching Learning Aids only | `subjectId`, `keyFeatures`, `store`, `status` |
| Tactile Diagrams only | `subjectIds`, `diagramTypeIds`, `description`, `source`, `pageNumber` |

- Creation requires a title. The server generates the slug from the title and updates it on rename. Use the same item ID to retrieve the renamed record.
- On edit, send only the requested changes. An empty list clears all links in that field. To add or remove one link, read the current list and submit the intended full list of taxonomy IDs. Use a single subject ID for an aid and a list of subject IDs for a diagram.
- Send `canRequest` as a boolean. A Teaching Learning Aid accepts `available` or `unavailable` for its status. The server calculates Book and Tactile Diagram availability from linked formats and diagram types respectively.
- Supply the image description when setting its origin to `Manual`, `AI Generated`, or `Modified`. Use an existing image URL for a cover or item image.
- Check that the connected tool exposes every requested field before submitting. If any are missing, identify them and explain that the plugin's tool list needs refreshing. Leave the item untouched so a partial edit or title-only creation is never reported as the requested change.

## Taxonomy mutations

- Use `create_admin_taxonomy_item`, `update_admin_taxonomy_item`, and `delete_admin_taxonomy_item` only with a supported family, taxonomy type, and exact returned taxonomy ID.
- The editable taxonomy fields are `title` and `description`. The server assigns a stable uppercase ID and generates the slug from the title. Renaming the value refreshes its slug and preserves its ID and catalog references.
- Before deleting, retrieve or review the taxonomy value and state that catalog references can block deletion. Never replace a taxonomy ID with its slug or display title.
- Use `bulk_import_admin_taxonomy` only with a supported target and validated CSV content; it may create or update records.

## Mutation workflow

1. Resolve the effective role, retrieve the current record or relevant taxonomy list, and identify the exact target.
2. Validate the proposed fields against the live MCP input schema. Explain the intended change and whether it creates, updates, or moves records to the Recycle Bin.
3. Execute only after the user has clearly authorized that exact mutation. Always request fresh confirmation immediately before permanent deletion or a bulk import that can update existing records.
4. Report the tool result precisely. When possible, retrieve the affected record afterward and distinguish successful verification from an accepted but unverified mutation.

## Safety and response rules

- Do not turn a request for instructions, a preview, or a comparison into an actual mutation.
- Do not silently broaden a single-record request into a bulk operation.
- Present audit actors as the returned full name paired with the matching Membership ID. Never expose Firebase UIDs or credentials.
- State whether the operation was created, updated, deleted, rejected by dependencies, denied by role, or not executed.

## Requestability and submission failures

Books need linked formats and Tactile Diagrams need linked diagram types before they can be requested. Review current catalog detail when diagnosing a configuration failure. A creation timeout or account denial does not justify changing the catalog's Requestable setting, disabling verification or editing transaction records; use the transaction workflow to establish the saved outcome first. Change catalog configuration only when current returned evidence and the user's authorization identify that change.
