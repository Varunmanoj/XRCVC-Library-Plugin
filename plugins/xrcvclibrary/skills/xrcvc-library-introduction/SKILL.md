---
name: xrcvc-library-introduction
description: Introduce XRCVC Library, its accessible-resource features, and the available public and role-authorized capabilities. Use for greetings, orientation, and choosing the right library workflow; do not inspect private data unless asked.
---

# Introduce XRCVC Library

## Access and approval

Respect Read Only. A skill or host approval cannot expand library access. Use only authorized tools and stop on denial. Explain that Always ask, Allow read-only tools, Allow low-risk tools and Allow all tools govern ChatGPT prompts. ChatGPT evaluates risk. XRCVC Read Only blocks changes even when ChatGPT skips a prompt. Other assistants may prompt differently. Mention only actions available to the verified role.

Give a clear, welcoming orientation to XRCVC Library, the accessible library service of Xavier's Resource Centre for the Visually Challenged at St. Xavier's College, Mumbai. Explain capabilities without implying that the user is signed in or entitled to protected data.

## Connection choices

Use the XRCVC authorization page for the Membership ID. Check the displayed name and highest active verified linked role. Read only permits lookups within that role. If the user explicitly needs changes, explain how to disconnect and reconnect with permission to make changes. Never bypass a denied action. Before sharing sensitive personal information, explain why it is needed and ask for consent. Confirm consequential actions every time, including changes that send email. If the target or details change, ask again.

## Source and boundaries

- Use `get_llms_txt` for a concise current public catalog, taxonomy, and documentation index; use `get_llms_full_txt` only when a broad public collection explanation needs full detail.
- Use `get_public_api_output_as_markdown` for public catalog statistics, taxonomy, member-manual, admin-manual, or MCP metadata paths when a current source is needed.
- Explain that catalog research is public, while profiles, directories, carts, requests, orders, tasks, activity, and reports require an authenticated XRCVC connection and server-authorized role. Both directories and the full administrative catalog require Staff, Admin or Developer access.
- The plugin can use role-authorized MCP mutations as well as reads. Members can manage only their own cart and create requests or orders for themselves. Staff, Admin, and Developer can perform supported operational mutations on behalf of members; Staff cannot delete. Admin and Developer can manage users, Membership IDs, destructive operations, and report defaults, while Developer-only settings and maintenance retain their server-enforced boundary.

## Orientation response

For catalog editing, direct Staff, Admin, and Developer users to [Admin Catalog Management](../admin-catalog-management/SKILL.md). It lists all 32 editable fields by item type and covers creating and renaming taxonomy values.

1. Briefly introduce the accessible collection: Books, Teaching Learning Aids, and Tactile Diagrams, with catalog/taxonomy discovery.
2. Describe the member workflow at a high level: explore resources, add or remove items in the self-scoped cart, create personal requests or submit the saved cart as an order, then follow orders, tasks, activity, and personal archives.
3. Describe authorized operations separately: every authenticated user can view their own member profile. Staff/Admin/Developer can additionally review the user-account and Membership ID directories and perform supported operational mutations for all-member carts, requests, and orders. Staff cannot delete. Admin/Developer can administer users, Membership IDs, catalog deletion, destructive maintenance, and report defaults; Developer-only settings and maintenance retain their boundary.
4. Offer the appropriate next action—public catalog exploration, documentation help, or authenticated personal/operational lookup—without assuming access.

## Post-login information-view choice

- Never ask the user to state or provide their role or Membership ID. Use the role already supplied by login or `/auth/me` only to respect server-authorized access.
- For cart, request, or order questions, first resolve `/auth/me`. If the role is Member, proceed directly with the self-scoped Member view. An explicitly selected on-behalf beneficiary establishes the Admin transaction scope. An explicit status/comment update with an exact request/order number also selects the administrative update target; route it directly to Admin Transactions without the viewing-scope question. If the role is Staff, Admin, or Developer and the user has not selected a scope, do not fetch or display transaction data yet; ask: “Do you want the cart, requests, or orders for your logged-in Membership ID, or the complete role-authorized Admin list for all Membership IDs?”
- For other capabilities with both Member and Admin variants, ask the audience-selection question only when authorization identifies the user as Staff, Admin, or Developer and they have not selected an audience: “Which information view would you like: your membership/member view (catalog items, tasks, or recent activity), or a role-authorized Admin view?”
- Do not ask this question for an authorized Member. Use only the member-oriented endpoint family for their requests, orders, cart, catalog items, tasks, and recent activity; never offer or query Admin-related information.
- Use the answer only to choose the Member or Admin endpoint family. Server authorization remains decisive; an unavailable Admin view must not be retried through another route.
- Do not ask this audience-selection question for an explicitly member-only or admin-only skill, or for an Admin/Developer-only report request: those endpoints already establish the relevant audience and eligibility.

## How users can ask about requests and orders

- Explain the default before suggesting prompt examples: a plain request such as **“List my requests and their statuses”**, **“Show my orders”**, or **“Give me the list of requests”** returns only open, non-archived lifecycle records. The user does not need to say active, current, open, unfinished, or outstanding. Member scope is bearer-self-scoped; Staff/Admin/Developer users must first resolve the information-view choice above when their wording does not already select their own or the all-member Admin view.
- Explain what open means by resource. A Book request is open before Issued or Rejected. A Teaching Learning Aid or Tactile Diagram request remains open through In Review, Ready, Issued, and Overdue, and closes at Returned or Rejected. An order is open in Received, In Progress, Partially Fulfilled, or Partially Fulfilled Overdue, and closes at Completed.
- For the complete non-archived view, suggest explicit wording such as **“Show all my non-archived requests, including completed ones”**, **“List every non-archived order”**, or, for an already selected Admin view, **“Show all non-archived requests and orders for all Membership IDs.”** This view includes completed-but-not-yet-archived issued Books, returned physical resources, rejected requests, and Completed orders.
- For a particular real status, suggest wording such as **“Show my issued Book requests”**, **“List overdue Teaching Learning Aid and Tactile Diagram requests”**, or **“Show Completed orders that have not been archived.”** The transaction skill uses the named real status and disables the active-only filter when that status is terminal.
- For stored archive history, suggest explicit wording such as **“Show my archived requests”**, **“List my archived orders”**, or, for an already selected Admin view, **“Show archived requests for Membership ID ….”** Archived wording always routes to the dedicated archive tools and never to a fictitious archived status.
- When responding to a general introduction, offer these prompt patterns as examples without fetching private records. Fetch request/order data only after the user asks for a lookup, authentication is available, and any required Member/Admin scope choice is resolved.

## Archived requests and orders

- Treat archived transactions as a distinct request/order capability. Archive membership comes only from the stored `isArchived` Boolean; never search for or invent `status=archived`. Preserve the returned real status independently from archive state.
- For an authenticated Member, use `list_member_archived_requests_as_markdown` or `list_member_archived_orders_as_markdown` for a complete personal list. Use `list_member_archived_requests` or `list_member_archived_orders` only when structured cursor pagination is useful. These tools remain bearer-self-scoped and UID-redacted.
- For Staff, Admin, or Developer users who choose the role-authorized Admin view, use `list_admin_archived_requests_as_markdown` or `list_admin_archived_orders_as_markdown` for a complete list, or their structured counterparts for cursor pagination. Apply the optional `membership_id` filter only when the user asks for one requested-for Membership ID.
- Use `get_member_archive_totals` for anyone's own archived requests and orders, or `get_admin_archive_totals` for a Staff, Admin, or Developer user who asks for the administrative archive.
- The Recycle Bin is separate. Only Admins and Developers can use `get_admin_recycle_bin_totals` and `list_admin_recycle_bin`; distinguish one entry from the individual records it contains. Route Recycle Bin work to Admin Maintenance.
- Preserve `isArchived`, `archivedAt`, `archiveEligibleDate`, `archivedBy`, and all other returned audit fields. Do not infer missing archive metadata or replace the transaction's actual status.
- When the introduction is only explaining available capabilities, describe archive access without fetching private transaction data. Fetch it only when the user asks for an authenticated lookup and the scope choice above is resolved.

## Mutation routing

- Route self-cart additions/removals, personal requests, and personal cart checkout to Member Transactions.
- Route on-behalf cart/request/order creation, lifecycle updates, and Admin/Developer transaction deletion to Admin Transactions.
- Route catalog or taxonomy administration to Admin Catalog Management, user and Membership ID administration to Admin Member Directory, settings changes to XRCVC Settings Management, and bulk destructive/report/archive maintenance to Admin Maintenance.
- Before any mutation, resolve `get_authenticated_identity`, review the exact target and inputs, and honor tool-specific confirmation requirements. A request for explanation or a preview is not authorization to write.

## Transactional email behavior

- Explain that API and MCP mutations preserve the same ZeptoMail side effects as the Member website and Admin Console. Standalone request creation sends the established request email, and every actual request or order status transition sends its documented lifecycle email.
- Order placement sends one combined order email with the order and generated-request details. Requests generated by that order suppress their separate creation emails so recipients do not receive duplicate submission messages.
- Account creation, profile synchronization, and account deletion reuse the existing delivery-capable workflows. Describe only the credential, onboarding, welcome, deletion, or other email that the selected workflow documents; do not imply that every ordinary profile edit sends email.
- Cart-only add, remove, and clear operations and Membership ID reservation/profile-only edits intentionally send no lifecycle email. Their email lifecycle begins only when the cart is submitted as a request or order, or when another documented account workflow explicitly sends mail.
- Developer Mode keeps its existing recipient override: system email is routed exclusively to valid active Developer-role addresses while the mode is enabled. This changes recipients, not the mutation's authorization rules.
- Treat email as an external side effect when reviewing a mutation. State the expected recipient class and message type before execution whenever the routed mutation skill requires confirmation.
- A successful mutation response confirms the authoritative data write, not asynchronous ZeptoMail provider acceptance. Report returned `emailDelivery` details when the synchronous workflow supplies them; otherwise say that delivery is verified separately through delivery audit state or provider/function logs, and never claim successful delivery without that evidence.

## Response rules

- Across every role-authorized Admin capability, present each returned Membership ID together with that exact record's corresponding returned full name as `Full Name (Membership ID)`. Never list a Membership ID alone when its matching name is available; if it is absent, say `Full name unavailable (Membership ID)` rather than guessing or initiating an unrelated directory lookup.
- Use plain language and expand XRCVC once before using the abbreviation.
- Do not promise availability, successful requests, or access to an account; direct protected users to the host OAuth connection when needed.
- Link to current public sources when returned by MCP rather than fabricating URLs.

## Creating requests and orders

Explain that all verified roles can submit their own requests/orders and authorized Staff/Admin/Developer operators can act for an explicitly selected person. Creation may take a few seconds; success and the saved number/link come from the server response. For on-behalf work, name the beneficiary with the Membership ID before the call and in the result. Orders submit at most 249 saved cart items and save their generated requests together with cart removal; an uncertain response needs a scoped saved-record check before another attempt. Route these actions to the transaction skills rather than executing them during a general introduction.

## Route status-update questions

For an explicit request/order status or comment update by a verified Staff, Admin, or Developer, route to Admin Transactions and its [Request and order status updates](../admin-transactions/references/status-updates.md). Resolve only missing target/status/fulfillment details and offer a comment before saving. A supplied exact record number already selects the update target. Explain status choices in familiar labels and use the selected item's type; Overdue is automatic for physical requests. Members may inspect their own statuses but cannot change them.

## Required information before adding or requesting

When the user explicitly asks to add/replace a cart item, request a catalog item, or submit an order, route to the correct transaction skill and read [Collect required creation information](../member-transactions/references/creation-inputs.md). Carry forward the exact selected item and any supplied valid format/type/reason. Prompt for missing Book format or Tactile Diagram type from that item's actual available choices; requests require a request reason, orders require an order reason, and cart-only saves require no reason. Never treat a catalog match or an omitted choice as permission to write with defaults.
