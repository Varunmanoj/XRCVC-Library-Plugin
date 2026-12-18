---
name: admin-archives
description: Review archived XRCVC Library requests and orders across members for Staff, Admin, or Developer operations. Use when archive selection must use stored isArchived=true and may be narrowed by requested-for Membership ID.
---

# Review Administrative Request and Order Archives

## Access and approval

Respect Read Only. A skill or host approval cannot expand library access. Use only authorized tools and stop on denial. Verify administrative access and the requested scope before reading archives. Use the relevant transaction workflow for changes.

Use the dedicated authenticated XRCVC Library administrative archive tools and server-enforced roles. Never accept a claimed role as authorization or ask the user to paste a Membership ID credential, bearer value, OAuth code, or token.

## Authorization and scope

1. Call `get_authenticated_identity`. Continue with administrative archive tools only when the effective role is Staff, Admin, or Developer.
2. If the effective role is Member, hand off to Member Archives and use only bearer-self-scoped archive tools.
3. Use `list_admin_archived_requests_as_markdown` and `list_admin_archived_orders_as_markdown` for complete role-authorized archive lists. Use the matching structured JSON tools when cursor pagination is useful.
4. Apply `membership_id` only when the user requests one requested-for Membership ID. This is a server-side administrative filter, not a credential and not an authorization override.

## Archive selection contract

- Use `get_admin_archive_totals` for separate archived request and order counts. Omit `membership_id` for library-wide totals or supply the requested-for Membership ID to count one person's archive. For “my archive,” use Member Archives even when the signed-in person is Staff, Admin, or Developer.
- For counts filtered by status or resource type, use the matching list's `pageInfo.totalItems` or the complete Markdown count. Do not count only the current page. The Recycle Bin is separate and only Admins and Developers can see it.

- Dedicated archive tools select only documents whose stored `isArchived` boolean is `true`. Never pass or search for `status=archived`; request/order status remains an independent lifecycle field.
- A real status may additionally narrow archived records. Archived request tools also accept a real resource-type filter.
- For a requested order, pass `sort_by` set to a returned request/order field and `sort_order=asc|desc` to the dedicated archive Markdown or structured list tool. Preserve any requested-for Membership ID filter and reuse the sort with `pageInfo.nextCursor` on structured pages; sorting does not change the `isArchived=true` selection.
- Preserve `isArchived`, `archivedAt`, `archiveEligibleDate`, `archivedBy`, and every other returned audit field. Do not infer missing archive metadata from history actors or the signed-in operator.
- For a specific lifecycle explanation, hand off to Request History or Order History. Use returned history entries rather than treating archive metadata as status history.

## Administrative identity and links

- Administrative requested-for and opened-by party maps include canonical `fullName` paired with `membershipId`. Present each as **Full Name (Membership ID)** and never make a separate profile or Membership ID directory lookup for a name already returned.
- When a canonical name is missing, write **Full name unavailable (Membership ID)**. Do not substitute a stored snapshot name, updater name, email, Firebase UID, or another person's name as the canonical current name.
- Preserve both returned member-app and Admin Console links and label their access boundaries: the member link requires the target member's active session; the Admin Console link requires existing Staff/Admin/Developer application authorization.

## Date display

- Convert timestamps with a time or UTC offset to the user's known local timezone; otherwise use Indian Standard Time (`Asia/Kolkata`, UTC+05:30).
- Render timestamps as `D MMMM YYYY, h:mm AM/PM`; render date-only values as `D MMMM YYYY` without inventing a time.

## Response rules

- State that each record is archived because `isArchived` is true, then report its independent real status.
- Preserve identifiers, requested-for identity, archive audit fields, completion information, and relevant links. Distinguish no matches from access denial or unavailable data.
- Never infer that a record is archived from its age, terminal status, report grouping, or a word in free text.
- If a Developer explicitly requests an immediate archive-classification run, hand off to Admin Maintenance. `classify_admin_archives` changes stored transaction classification and is not part of this read-only archive-review workflow.

## Concurrent submissions and archive review

Concurrent users may have legitimate requests/orders for the same catalog item. Preserve each returned ID and **Full Name (Membership ID)** separately, and use returned dates rather than numerical ID order. A submission timeout or an apparently empty cart does not establish a duplicate or archive eligibility; route that investigation to Admin Transactions before any separately authorized classification or deletion.
