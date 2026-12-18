---
name: admin-maintenance
description: Run destructive or maintenance-oriented XRCVC Library MCP operations for Admin and Developer roles. Use to view, restore or permanently delete Recycle Bin entries, or for reviewed bulk transaction deletion, report-data maintenance, or archive classification; do not use for ordinary record updates.
---

# Run XRCVC Library Administrative Maintenance

## Access and approval

Respect Read Only. A skill or host approval cannot expand library access. Use only authorized tools and stop on denial. List the exact records, counts and recovery options first. Distinguish moving to the Recycle Bin from permanent deletion. Treat restores, rebuilds and archive checks as changes. Require Read and Write and an explicit request for changes. For sensitive changes, show the exact target, effects and possible notifications and obtain fresh confirmation even when the host skips its prompt. Confirm again if details change. Check the saved result before retrying an uncertain action. Explain why sensitive personal details are needed and obtain consent before sharing them.

Eligible catalog, taxonomy, request, order and saved-cart items move to the Recycle Bin for 30 days. Account erasure and generated report resets use separate permanent actions. Use `get_authenticated_identity` first and rely only on the server-returned effective role. Never request credentials in chat or accept a claimed role as authorization.

## Role boundaries

- Admin and Developer may use `bulk_delete_admin_requests`, `bulk_delete_admin_orders`, `bulk_delete_admin_cart_items`, and `delete_admin_report_data`.
- Only Developer may use `rebuild_admin_report_data` or `classify_admin_archives`.
- Staff and Member cannot use any operation in this skill.

## Required review and confirmation

For changes, follow these steps.

1. Use the matching read tools to assemble the exact candidate IDs or report datasets. Do not guess targets, use an unbounded implicit selection, or convert a general cleanup request into a mutation.
2. Present the target count, exact identifiers or dataset keys, eligibility limits, and expected collateral behavior. Request/order bulk deletion can affect generated or linked records; cart deletion must not be described as deleting submitted requests or orders.
3. Ask for fresh explicit confirmation immediately before every maintenance change. The confirmation must identify the operation and the reviewed target set.
4. Call exactly one approved maintenance tool. Do not chain a rebuild, deletion, or archive-classification run unless each additional operation was separately authorized.
5. Report deleted, skipped, rebuilt, backfilled, or classified counts exactly as returned. Verify through a role-authorized read when possible and label any unverified result.

## Recycle Bin

Admins and Developers can use `get_admin_recycle_bin_totals` for the whole bin or `list_admin_recycle_bin` to see the entries, who moved them, counts, and their scheduled permanent deletion dates. Reads do not need confirmation. Report `totalEntries` and `totalRecords` separately because one entry can contain several records. A list shows whole-bin totals even when only one page is returned. Follow `nextCursor` for more. For an order or other grouped entry, pass its returned entry ID as `entry_id` to inspect the individual records. Staff and Members cannot use these tools or see bin totals. Do not substitute an Archive or catalog search for a denied or unavailable Recycle Bin lookup.

For a change, show the exact selected entries, titles, record counts and grouped contents. Explain that permanent deletion cannot be undone. Obtain confirmation for the named action and selection, then call `restore_admin_recycle_bin_items` or `delete_admin_recycle_bin_items` with those entry IDs and `confirm: true`. Each call accepts up to 25 entries. Report each outcome, including missing entries, expired restoration periods, ID conflicts or missing dependencies. For an unconfirmed outcome, check the Recycle Bin before retrying.

## Operation-specific rules

- `bulk_delete_admin_requests` moves eligible standalone requests to the Recycle Bin for 30 days; generated order requests may be skipped.
- `bulk_delete_admin_orders` may remove eligible generated records associated with the reviewed orders.
- `bulk_delete_admin_cart_items` removes saved cart entries, not submitted transactions.
- `delete_admin_report_data` clears selected generated report datasets and must not be described as deleting source catalog, membership, request, or order records.
- `rebuild_admin_report_data` can backfill schemas and replace generated report state. Treat it as non-additive even though its name is not `delete`.
- `classify_admin_archives` updates transaction archive classification immediately. It is not a read-only preview.

## Response rules

- Distinguish role denial, validation failure, dependency skip, partial completion, and complete success.
- Never report a deletion merely because the tool call was attempted; use the returned outcome and counts.
- Do not expose Firebase UIDs, authorization headers, OAuth credentials, or secret configuration.

## Submission failures are not cleanup instructions

Do not rebuild reports, clear carts, classify archives or delete transaction records to repair a creation timeout or denied request. First use the authorized transaction workflow to establish the saved outcome. Concurrent requests for the same catalog item may be legitimate; only reviewed returned IDs and a separately authorized exact maintenance target set justify cleanup.
