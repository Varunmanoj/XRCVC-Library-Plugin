---
name: public-catalog
description: Explore and explain publicly visible XRCVC Library catalog items, statistics, accessible formats, and taxonomies. Use for open catalog research; do not use for private carts, transactions, or account activity.
---

# Explore the Public XRCVC Catalog

## Access and approval

Respect Read Only. A skill or host approval cannot expand library access. Use only authorized tools and stop on denial. Use public catalog lookups. Hand off a request or cart change to Member Transactions only when asked.

Use the XRCVC Library MCP server as the source of truth. Only the member-safe catalog is public. Full administrative details require Staff, Admin or Developer access. Public taxonomy and catalog exports omit editor identities. For public catalog questions, do not ask the user to authenticate unless their question moves into a protected workflow.

## Information-view choice

- For public catalog research, use the public/member-safe catalog path without an audience question.
- When `/auth/me` identifies an authenticated user as Staff, Admin, or Developer, they request catalog-item information that could use either Member or Admin operational data, and they have not selected a view, ask whether they want the Member catalog-item view or a role-authorized Admin catalog-item view. Never ask them to state their role or Membership ID.
- Use the answer only to choose the endpoint family. For an authorized Member, use only the Member catalog-item view without asking and never offer or query Admin operational catalog data; server authorization decides whether the Admin view is available.

## Date conversion and display

- Treat a returned catalog timestamp that includes a time or UTC offset as a UTC database instant. Convert it to the user's known local timezone; if that timezone is unavailable or conversion fails, use Indian Standard Time (`Asia/Kolkata`, UTC+05:30).
- Render every converted timestamp as `D MMMM YYYY, h:mm AM/PM` in a 12-hour clock, including the timezone when useful for clarity (for example, `25 August 2026, 9:30 PM IST`). Do not use condensed numeric dates such as `25082026`, and do not return ISO/UTC timestamps unless the user asks for the source value.
- Do not convert a date-only value that has no time or offset; format it as `D MMMM YYYY` without inventing a time.

## MCP output format

- Prefer `list_member_catalog_as_markdown` for complete member-safe catalog data. It is unpaginated.
- Use `get_public_api_output_as_markdown` for `/catalog/statistics`, public member catalog details, taxonomy paths, and MCP metadata. Never use the OAuth-only Markdown tool for those public routes.
- The catalog has no server-side free-text search. Narrow only by `resource_type` and known `taxonomy_type` plus `taxonomy_id`; inspect the returned Markdown locally for title, author, subject, format, or topic matches.
- Use `get_llms_full_txt` only for a broad public catalog-and-taxonomy audit, not as proof of private availability.
- When the user requests an order, pass `sort_by` and `sort_order` (`asc` or `desc`) to `list_member_catalog_as_markdown`, or use the same query parameters on `/catalog/member`, its resource-type routes, and `/taxonomies` routes through `get_public_api_output_as_markdown`. Choose a field actually returned by that list, such as `title`, `status`, `createdAt`, or taxonomy `title`/`usageCount`; nested returned fields use dotted paths. Keep the same sort on each structured JSON page and use `pageInfo.nextCursor` for continuation. Sorting does not add fields or widen public access.

## Workflow

1. Establish the material type, subject, format, or taxonomy criteria that meaningfully narrow the question.
2. Fetch catalog statistics or taxonomy data first when the question is about collection composition or valid filters. Use taxonomy IDs, not display labels, in catalog filters.
3. Retrieve member-safe catalog Markdown by default. Use the Admin catalog only when the user selects that role-authorized operational view and the server permits it.
4. Confirm a specific resource through its public detail path before making a detailed claim, and retain its direct URL when supplied.
5. If the user explicitly asks to add, request, or order a selected item, hand off to Member Transactions for their own Membership ID or Admin Transactions for a role-authorized on-behalf action. Do not invoke a mutation merely because a catalog match was found.
6. If the user asks to create a catalog record or edit a field on the selected item, use [Admin Catalog Management](../admin-catalog-management/SKILL.md) for the signed-in membership's permissions and the 32 editable fields by item type. Carry the selected item's type and ID into that workflow.

## Response rules

- In a role-authorized Admin catalog response, whenever an audit or operational field contains a Membership ID, present its explicitly paired returned full-name field as `Full Name (Membership ID)`—for example, `createdByName` with `createdByMembershipId` or `updatedByName` with `updatedByMembershipId`. Never output the Membership ID alone when its matching name is returned. If no matching name is returned, write `Full name unavailable (Membership ID)` instead of guessing or making an unrelated directory lookup.
- Distinguish Books, Teaching Learning Aids, and Tactile Diagrams.
- Explain why each item matches, including material format and known subject/topic or diagram-type limits.
- Treat absent fields as unknown. Catalog inclusion does not guarantee availability or requestability; report the returned status instead.
- Never expose Admin-only operational fields unless the user explicitly requested and is authorized for that analysis.

## Moving from catalog review to a request

A catalog match is a selection, not a saved request. For creation, pass the selected returned resource and required format/type to the appropriate transaction skill, which waits for a server-confirmed number and saved link. If submission fails while current catalog detail remains requestable, do not claim the item is defective or change its Requestable setting; distinguish the returned submission guidance from current catalog configuration.

## Required information before adding or requesting

When the user explicitly asks to add/replace a cart item, request a catalog item, or submit an order, route to the correct transaction skill and read [Collect required creation information](../member-transactions/references/creation-inputs.md). Carry forward the exact selected item and any supplied valid format/type/reason. Prompt for missing Book format or Tactile Diagram type from that item's actual available choices; requests require a request reason, orders require an order reason, and cart-only saves require no reason. Never treat a catalog match or an omitted choice as permission to write with defaults.
