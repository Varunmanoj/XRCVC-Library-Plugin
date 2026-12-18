## 1.0.15

All 15 skills explain authorization and review. The connector guide and local reports distinguish role eligibility, XRCVC consent, sensitive changes and host prompts. Profile creation and optional profiles during registration now flag possible name changes. Account creation flags the supplied email destination.

# Changelog

## 1.0.14 — 2026-12-18

Prepared the Muse connector materials and separate public ChatGPT directory ZIP. Updated the skills for read-only access, administrative catalog and Membership ID permissions, server-generated passwords and protected account data. Added an offline release builder that compares the live inventory to the connector guide.

## 1.0.13 — 2026-12-08

Added personal and administrative Archive totals and separate Recycle Bin entry and record totals. Updated the shared archive, maintenance, and introduction skills and added Gemini CLI packaging alongside ChatGPT/Codex and Claude.

## 1.0.12 — 2026-12-04

Removed activity reporting and field-change history tools. Creator and editor information, transaction status timelines and Recycle Bin actions remain available.


All notable changes to this project will be documented here.

## 1.0.11 - 2026-12-04

- Admins and Developers can open MCP activity in ChatGPT and combine tool, Membership ID, India date and outcome filters.

## 1.0.10 - 2026-12-04

Admins and Developers can inspect the Recycle Bin and confirm selected entries for restoration or permanent deletion in ChatGPT. Each change links to its item history.

## 1.0.9 - 2026-12-04

- Admins and Developers can review private item histories and grouped CSV uploads. Catalog and taxonomy imports preserve retained records.

## 1.0.8 - 2026-12-04

- Ask for missing details by catalog item and action. Explain the minimum for creating or editing each resource type and the choices needed for requests and mixed-cart orders.

## 1.0.7 - 2026-12-04

- Documented all 32 editable catalog fields by item type, how catalog and taxonomy renames update slugs, and how to handle a connected tool that exposes only some requested fields. Introduction and Public Catalog now direct editing requests to Admin Catalog Management.

## 1.0.4 - 2026-10-06

- Updated all fifteen page/workflow skills for server-confirmed creation, scoped uncertain-response review, simultaneous legitimate records and role-safe saved-result verification.
- Added pending request/order communication with on-behalf full name and Membership ID, server-assigned numbers/links, 1–2,000 character reasons and the 249-item atomic checkout limit.
- Added own phone/disability profile updates and the Admin/Developer Email and Account Security report; aligned the inventory to 122 MCP tools and 43 mutations.
- Synchronized portable, Claude, Claude Marketplace and ChatGPT/Codex base versions to 1.0.4, and added the local cachebuster fallback for environments without the bundled helper.
- Deployed and read back MCP server 0.2.2 in `xrcvc-library`, `asia-south1`; live initialization includes pending-save, beneficiary, safe-retry and target-versus-credential guidance. Public `tools/list` returns 122 tools, including 43 mutations, and matches every submitted safety annotation.
- Validation passed: all fifteen skill entrypoints, package/version/role/privacy checks, three release-helper tests, 25 focused MCP tests and generated-reference freshness. Created and integrity-checked ChatGPT, Codex/portable and Claude 1.0.4 archives; every packaged skill file matches source. The ChatGPT archive preserves the previous registered plugin/app identity and does not introduce a duplicate direct MCP binding.
- Archive paths, checksums and version evidence are recorded in `release-archives/plugin-release-1.0.4.json` and `SHA256SUMS-1.0.4.txt`. Source changes remain uncommitted; no marketplace/store publication or installed-host reload/upload was performed. Installed skills require a host update/reload; live function version, prepared package and host installation are separate evidence surfaces.

## 1.0.3 - 2026-09-24

- Updated Member and Admin cart guidance for per-item added date, time, and actor information, including legacy items with missing attribution. Per-item last-update fields are no longer part of the response.
- Documented cart item sorting by added time, title, resource type, requestability, and role-appropriate actor fields, with sort options preserved across structured pages.
- Synchronized the portable, Claude, Claude Marketplace, and ChatGPT/Codex release versions and refreshed the Codex cachebuster.

## 1.0.2 - 2026-09-24

- Updated catalog, taxonomy, request, order, archive, and Admin report skills for the deployed API/MCP `sort_by` and `sort_order` controls, including name fields and cursor continuity.
- Added guidance for the separate Admin/Developer Catalog Taxonomy Breakdown report and its eight aggregate tables.
- Synchronized the portable, Claude, Claude Marketplace, and ChatGPT/Codex release versions and refreshed the Codex cachebuster.

## 0.2.3 - 2026-09-19

- Required request and order success responses to list the actual server-created requests with catalog title, selected format or diagram type, reason, status, and identifiers instead of returning a generic confirmation.
- Clarified that blocked catalog items are excluded from a partial order only after explicit confirmation, never create requests, and must be reported separately with generic Member assistance or the specific Admin-visible cause.
- Made Member and Admin cart reads return current per-item requestability and aggregate checkout readiness, including the reverse transition when requestability is restored on a later API/MCP call.
- Kept Member blocked-item guidance generic while exposing manual-disable, incomplete-configuration, and missing-record causes only to administrative cart reads.
- Required Member and Admin order tools to surface current non-requestable cart items and obtain exact, fresh confirmation before placing a partial order.
- Documented that skipped catalog items are not requested and are removed when the submitted cart is cleared, and required assistants to report those titles explicitly.
- Kept internal requestability causes Admin-only: member agents provide generic XRCVC staff-contact guidance, while administrative agents may distinguish manual disablement from incomplete requesting configuration using current catalog detail.
- Marked order creation as destructive because successful checkout clears persistent cart records.
- Synchronized the portable, Claude, Claude Marketplace, and ChatGPT/Codex plugin versions and refreshed the Codex cachebuster.

## 0.2.2 - 2026-09-19

- Expanded the XRCVC Library Introduction skill to describe the channel-independent ZeptoMail behavior for API and MCP mutations.
- Documented standalone request, combined order, lifecycle-status, account-workflow, Developer Mode recipient-override, and intentionally email-silent cart/Membership ID operations.
- Required assistants to distinguish a successful authoritative data write from asynchronous provider acceptance and to use returned delivery evidence without overstating delivery.
- Synchronized the portable, Claude, Claude Marketplace, and ChatGPT/Codex plugin versions and refreshed the Codex cachebuster.

## 0.2.1 - 2026-09-18

- Allowed every authenticated role to read the Membership ID reservation/shared-profile directory while retaining Member read-only enforcement.
- Redacted sign-in methods, account-security state, linked-login rows, and Admin Console links from Member directory results.
- Bound accessibility-setting updates to the authenticated Membership ID and aligned MCP destructive annotations for updates, replacement-capable cart adds, imports, rebuilds, and classification.
- Synchronized the portable, Claude, Claude Marketplace, and ChatGPT/Codex plugin versions and refreshed directory skill guidance.

## 0.2.0 - 2026-09-18

- Expanded the plugin from 79 read tools to the complete 121-tool FastMCP 0.2.0 contract, including 42 role-authorized mutations.
- Added self-scoped member cart, request, and order mutations while keeping Membership ID as the single identity source.
- Added Staff/Admin/Developer on-behalf transaction creation and lifecycle updates, with deletion restricted to Admin and Developer.
- Added catalog/taxonomy, user/Membership ID, settings, bulk import, and protected maintenance skill coverage with explicit review and confirmation boundaries.
- Added dedicated Admin Catalog Management, XRCVC Settings Management, and Admin Maintenance skills and updated all host manifests to fifteen skills.
- Updated ChatGPT submission annotations and tests so writes, overwrites, and destructive operations are distinguished from read-only tools.

## 0.1.14 - 2026-09-01

- Kept the portable, Claude, Claude Marketplace, and ChatGPT/Codex base versions synchronized.
- Added durable repository guidance and package validation that reject cross-host version drift.

## 0.1.13 - 2026-09-01

- Made bare request/order list and status questions default to the server-enforced active lifecycle view, even when users do not say “active” or “current.”
- Added explicit skill routing for all/every/non-archived views through `active_only=false`, while archived wording continues to use only the dedicated archive tools.
- Defined resource-aware active states: Books end at Issued or Rejected; Teaching Learning Aids and Tactile Diagrams end at Returned or Rejected; orders end at Completed.
- Added introduction-skill prompt examples that explain how to request default open lists, complete non-archived lists, exact statuses, and dedicated archived lists for Member and Admin views.

## 0.1.12 - 2026-09-01

- Defined current, active, ordinary, and explicitly non-archived transaction questions as complete `isArchived=false` views rather than implicit lifecycle-status filters.
- Required issued Books, returned Teaching Learning Aids and Tactile Diagrams, rejected requests, and Completed orders to remain visible while they are not archived, even when `completedDate` is present.
- Added separate unfinished/action-needed classification rules and refreshed portable, Claude, marketplace, and Codex package versions.

## 0.1.11 - 2026-08-26

- Added dedicated Member Archives and Admin Archives skills that select requests/orders through the stored `isArchived` Boolean and never through a fictitious archived status.
- Added guidance for all eight archived-list MCP tools, including member self-scope, Staff/Admin/Developer authorization, optional administrative Membership ID filtering, audit-field preservation, and real-status separation.
- Extended the XRCVC Library Introduction skill to present archived requests and orders as an available role-aware capability and route authenticated lookups to the dedicated archive tools.
- Updated transaction and history skills to hand archive questions to the dedicated archive skills, and refreshed portable, Claude, marketplace, and Codex package versions.

## 0.1.10 - 2026-08-25

- Added role-aware transaction scope guidance: Staff, Admin, and Developer users are asked whether they want their own records or the all-members administrative view, while Member users go directly to their self-scoped data.
- Standardized every admin-facing skill to render matching identities as **Full Name (Membership ID)** across transactions, histories, reports, directories, tasks, and catalog audit information.
- Updated administrative cart, request, and order guidance to consume the canonical `fullName` returned directly by API/MCP responses without performing a separate member-directory lookup.
- Refreshed portable, Claude, marketplace, and Codex package versions and the Codex cachebuster.

## 0.1.9 - 2026-08-25

- Added complete byte-for-byte Member and Owner's Manual MCP tools.
- Added self-scoped member profile and role-authorized user-account and Membership ID directory tools, including complete unpaginated Markdown companions and the Staff/Developer privacy boundary.
- Added the automatically discoverable Admin Member Directory skill and extended member guidance to use the self-profile tool without probing administrative routes.
- Updated the ChatGPT submission inventory to the 71-tool MCP contract and refreshed portable, Claude, marketplace, and Codex package versions.

## 0.1.8 - 2026-08-25

- Updated Request History and Order History guidance for the new `adminName` plus `adminMembershipId` fields in JSON and Markdown output.
- Standardized human updater labels as **Name (Membership ID)** across parent-order and generated-request timelines without reconstructing Firebase UIDs.
- Documented that system-generated or unresolved legacy events may omit the updater Membership ID, and refreshed portable, Claude, and Codex package versions.

## 0.1.7 - 2026-08-24

- Added explicit member/admin request-history and order-history MCP tools, with complete generated-request timelines and stored request-trigger context for order transitions.
- Added focused Request History and Order History skills for Claude, ChatGPT, and Codex.
- Documented human-readable ready-state collection locations while preserving member UID redaction and member/admin link boundaries.
- Updated the ChatGPT submission inventory to the 62-tool MCP contract and refreshed portable, Claude, and Codex package versions.

## 0.1.6 - 2026-08-24

- Split request, order, and cart tools into explicit member/self and Staff/Admin/Developer administrative contracts.
- Updated member transaction guidance for recursively UID-redacted responses and member-only links.
- Expanded administrative transaction guidance to saved carts and both labeled member-app and Admin Console links.
- Updated the ChatGPT submission inventory to the 58-tool MCP contract and refreshed portable, Claude, and Codex package versions.

## 0.1.5 - 2026-08-24

- Updated Member and Admin transaction skills for the expanded request/order MCP schema, including complete `requestedFor` and `openedBy` party maps, Disability Type, and `createdOnBehalfOfSomeoneElse`.
- Added order-specific guidance for history, reason, linked request/resource identifiers, counts, and parent-order attribution without inventing missing fields or timestamps.
- Kept carts distinct from submitted requests/orders and documented the structured JSON pagination contract alongside complete unpaginated Markdown.
- Refreshed the portable, Claude, and ChatGPT/Codex package versions so clients can detect and install the updated skills.

## 0.1.4 - 2026-08-19

- Published same-origin 192px and 512px XRCVC Library MCP implementation icons for compatible connected-app clients.
- Preserved the existing OAuth URL, tool names, three skills, role enforcement, and read-only behavior.
- Standardized developer, author, owner, and publisher metadata as `Xavier's Resource Centre for the Visually Challenged` across OpenAI/Codex, portable Agent Plugins, and Claude packages.

## 0.1.3 - 2026-08-19

- Added Claude.ai cloud installation guidance for the GitHub marketplace plugin and the connector-only fallback.
- Documented Anthropic community marketplace submission routes and the separate connector favicon/listing artwork behavior.
- Corrected Claude repository metadata and bumped the pinned Claude plugin version so cloud clients refresh the package.

## 0.1.2 - 2026-08-19

- Added the anonymous `get_public_api_output_as_markdown` workflow for public member-catalog detail, catalog statistics, taxonomy, manual, and MCP metadata paths.
- Kept `get_api_output_as_markdown` OAuth-only for identity, transaction, cart, task, administrative catalog, and report paths.
- Updated the catalog skill so an unauthenticated public lookup no longer selects a tool descriptor that forces sign-in.

## 0.1.1 - 2026-08-19

- Changed the plugin category from Productivity to Education across Codex, ChatGPT setup guidance, and Claude marketplace metadata.
- Added explicit XRCVC small and large icon metadata to all three OpenAI/Codex skills so the app does not choose inconsistent fallback glyphs.
- Updated all three skills to prefer complete MCP Markdown outputs over paginated JSON lists.
- Switched the account skill to the deployed `list_member_tasks_as_markdown`, `list_admin_tasks_as_markdown`, and `get_member_recent_activity_as_markdown` tools and their explicit forward-only API routes.
- Clarified that Member Tasks and Member Recent Activity are bearer-self-scoped views available to authenticated Developer, Admin, Staff, and Member roles; Admin Tasks remains the separate all-operator view.
- Connected the public Terms of Service and Plugin Support URLs to the OpenAI/Codex, portable Agent Plugins, and Claude package metadata supported by each format.
- Added validation that prevents the website, privacy, terms, and support listing URLs from drifting across connector packages.

## 0.1.0 - 2026-08-19

- Added OpenAI/Codex, Agent Plugins 1.0, and Claude plugin manifests.
- Added the XRCVC Library OAuth MCP connection.
- Added catalog, cart, and account/activity skills.
- Added XRCVC Library branding, marketplace metadata, validation, and installation documentation.
