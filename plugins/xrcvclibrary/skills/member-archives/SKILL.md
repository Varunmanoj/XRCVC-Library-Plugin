---
name: member-archives
description: List and count the signed-in person's archived XRCVC Library requests and orders. Use for personal archive questions that must select stored isArchived=true records; do not use for current transactions or another member's records.
---

# Review My Archived Requests and Orders

## Access and approval

Respect Read Only. A skill or host approval cannot expand library access. Use only authorized tools and stop on denial. Read only the connected member’s archived records. An archive lookup is never approval to change a transaction.

Use the dedicated authenticated XRCVC Library archive tools. The server derives the Membership ID from the connection and enforces self-scope; never ask for a Membership ID, bearer value, OAuth code, or token in chat.

## Archive selection contract

- Use `get_member_archive_totals` for separate counts of your own archived requests and orders without retrieving records. This applies to every role when the user says “my archive.”
- For counts with filters, use the matching list's `pageInfo.totalItems`, not its page size. Complete Markdown includes the count for the same filters. Never count Recycle Bin items in an archive.

- Use `list_member_archived_requests_as_markdown` and `list_member_archived_orders_as_markdown` for complete archive lists. Use `list_member_archived_requests` or `list_member_archived_orders` when structured paginated JSON is useful.
- These tools select only documents whose stored `isArchived` boolean is `true`. Never pass or search for `status=archived`, because requests and orders retain their real lifecycle status independently from archive state.
- A real request/order status filter may additionally narrow the already archived records. Archived request tools also accept a real resource-type filter.
- Member archive output is bearer-self-scoped, recursively Firebase-UID-redacted, and contains only member-app transaction links.
- For a requested order, pass `sort_by` set to a returned request/order field and `sort_order=asc|desc` to the dedicated archive Markdown or structured list tool. Keep the same sort on every JSON continuation with `pageInfo.nextCursor`; the stored `isArchived=true` selection stays in force.

## Fields to preserve

- Preserve `isArchived`, `archivedAt`, `archiveEligibleDate`, and `archivedBy` when returned. Do not invent a missing audit field or infer who archived a record from another actor field.
- Preserve the real `status`, request/order ID, title or linked request IDs, completion information, and `memberRequestUrl` or `memberOrderUrl` independently from archive metadata.
- Treat `requestedFor`, `openedBy`, and `createdOnBehalfOfSomeoneElse` using the same member-safe transaction contract. Do not reconstruct `userId`, `firebaseUUID`, `adminUID`, or another Firebase identity field.
- For the detailed lifecycle of one archived request/order, hand off to Request History or Order History and use its self-scoped history tool; archive listing does not replace lifecycle evidence.

## Date display

- Convert returned timestamps with a time or UTC offset to the user's known local timezone. If it is unavailable, use Indian Standard Time (`Asia/Kolkata`, UTC+05:30).
- Render timestamps as `D MMMM YYYY, h:mm AM/PM`; render date-only values as `D MMMM YYYY` without inventing a time.

## Response rules

- Distinguish an empty archive from authentication failure, access denial, and tool unavailability.
- Never describe archive as a request/order status transition. State that the record is archived because `isArchived` is true, then report its separate real status.
- Do not expose an Admin Console link, another Membership ID's records, or Firebase UIDs from member archive output.

## Creation numbers and failed submissions

Request/order numbers are server-assigned identifiers and do not establish age or chronological order. Use returned dates and stored archive fields. An uncertain recent submission is not an archive lookup by default; route it to the self-scoped transaction workflow to check saved records before another attempt, without creating a replacement from the archive page.
