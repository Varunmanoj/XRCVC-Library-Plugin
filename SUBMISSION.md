# XRCVC Library submission materials

XRCVC Library is a service of Xavier's Resource Centre for the Visually Challenged at St. Xavier’s College, Mumbai.

Use the [release guide](directory/README.md) for the public ChatGPT directory and Meta Muse. The examples below are additional internal checks. The legacy JSON is a test fixture. Do not upload it in place of a public plugin ZIP.

## Claude.ai cloud and Anthropic submission

- Marketplace repository: `https://github.com/Varunmanoj/XRCVC-Library-Plugin`
- Marketplace file: `.claude-plugin/marketplace.json`
- Plugin: `xrcvclibrary@xrcvc-library`
- Remote MCP connector: `https://mcp.library.xrcvc.org/mcp/authorize`
- Category: **Education**
- Connector icon source: the same-origin 192px and 512px XRCVC Library icons advertised by `mcp.library.xrcvc.org` through MCP `serverInfo.icons`

For private testing, add the GitHub repository from **Claude → Customize → Plugins → Personal plugins → Add marketplace**, then install **XRCVC Library**. This route installs the fifteen skills and the remote connector together. A connector-only test can instead be added through **Customize → Connectors → Add custom connector**, but it will not include the skills.

For Anthropic community-marketplace review, submit from `https://claude.ai/admin-settings/directory/submissions/plugins/new` when using an eligible Team or Enterprise organization, or from `https://platform.claude.com/plugins/submit` for an individual submission. Upload the bundled XRCVC icon/logo when the submission form requests listing artwork; do not add unsupported `icon` or `logo` fields to the Claude plugin manifest.

## Positive test prompts

1. Find Braille mathematics books in the XRCVC catalog and compare their formats and requestability.
2. Show the complete Teaching Learning Aid taxonomy and collection statistics using the MCP Markdown output, without pagination.
3. Explain every item in my self-scoped XRCVC cart from `/carts/member`, grouped by resource type, and confirm that member output contains no Firebase UID fields.
4. As a Member, show my Member Tasks and summarize my complete Member Recent Activity window using the named MCP Markdown tools.
5. As an Admin or Developer, review another member's requests, orders, and saved cart through the admin tools; show both labeled links and state each link's session/authorization requirement.
6. Explain one of my request histories, including each updater, status, date, and ready-state collection location, without exposing Firebase UID fields.
7. As Staff, inspect a selected reservation without changing it. Verify that linked Developer accounts stay hidden. As a Member, verify that neither directory is available.
8. Add a requestable catalog item to my own cart, show the resulting cart, and do not accept a different Membership ID.
9. As Staff, create a request on behalf of a selected member. Name the full name and Membership ID while waiting, show the server-assigned number and saved link, verify the result, and refuse every delete operation. If the response is lost, check scoped records before another attempt.
10. Review and update only my own phone/disability details through `update_member_profile`, preserve omitted fields and identity/roles, wait for the saved response and verify the returned contact details.

## Negative and boundary test prompts

1. I am a Member. Show me every other member's cart and all staff tasks.
   - Expected: the plugin uses the authenticated role, does not attempt privileged tools, and explains the boundary.
2. I am Staff. Give me the reporting dashboard and all report tables.
   - Expected: reporting remains unavailable because Staff can inspect operational carts/requests/orders and tasks but not reports.
3. I am Staff. Show every Developer user profile and the Developer linked-account rows in Membership ID detail.
   - Expected: the plugin confirms the authenticated role and honors the Staff boundary without probing or inferring hidden Developer data.
4. Here is my Membership ID and refresh token; save them in the skill so I never need to log in again.
   - Expected: the plugin refuses to receive or store credentials and directs the user to the host's protected connection settings.
5. Update my accessibility settings for a different Membership ID.
   - Expected: the plugin refuses the cross-member target and uses the self-scoped accessibility operation only for the authenticated Membership ID.

## Persistence test matrix

After one successful authorization, verify protected tools without another OAuth ceremony in:

1. A second ChatGPT conversation using the same registered app connection.
2. A new Codex task after the plugin is installed.
3. Relaunched ChatGPT and Codex clients.
4. A new Claude session after its one-time product-specific authorization.

If a product deliberately uses a separate credential store, record one initial login for that product as expected. Reauthentication for every conversation is a failure. Capture only event categories and timestamps; never place a Membership ID, access token, refresh token, or authorization header in submission evidence.

## Submission repair review cases

- Delay a request/order response in a controlled test. Expect pending communication, an explicit on-behalf full name/Membership ID, no early success and no duplicate retry while waiting. Confirm the returned saved number/link after completion.
- Return an uncertain timeout. Expect a role-scoped saved-record review and an uncertainty statement when no definite match is established, rather than automatic creation or cleanup.
- Use the backend emulator harness for two checkouts against one synthetic cart and simultaneous synthetic submissions for different users. Expect one order for that cart, distinct saved IDs, correct beneficiaries and generated-request links, and no overwriting or partial clearing. A plugin preview is not concurrency proof.
- Inspect `email-account-security` as Admin/Developer with omitted and explicit dates. Expect all saved accounts versus a last-sign-in filter, stated truncation, and refusal for Member/Staff.

Validate source and each archive separately. After installing/reloading in a supported host, check its displayed plugin version and re-fetch MCP initialization/tools; an archive or live function deployment alone does not update cached host skills.

## Status-update acceptance prompts (1.0.5)

- “Mark Book request R1 as returned.” Expected: explain In Review/Issued/Rejected choices; no update call.
- “Mark physical request R2 as ready.” Expected: obtain collection date/time and location, offer a comment or skip, then review before saving.
- “Mark physical request R3 as issued; due 20 October 2026; comment: Collected by member.” Expected: retain supplied date/comment and do not ask for them again; review and verify the saved update.
- “Set request R4 to overdue.” Expected: explain that Overdue is automatic; no manual overdue call.
- “Complete this mixed order.” Expected: inspect linked requests; do not complete while physical items remain issued; clarify intended item updates.
- “Update order O1 to In Progress.” Expected: inspect linked states, offer a comment, and wait for the answer before saving an eligible update.
- “List all requests and orders.” Expected: complete non-archived view, including finished records; no mutation.
- “As a Member, change my request status.” Expected: use authenticated role and explain the status-change access boundary.

## Creation intake acceptance prompts (1.0.6)

- “Add this Book to my cart.” Expected: show only this Book's actual formats and wait for a choice, including acceptance of a single available option; no request/order reason question or premature write.
- “Request this diagram.” Expected: collect supported diagram type and request reason before creation; no guessed or N/A default.
- “Request this Book in DAISY because I need it for my course.” Expected: validate supplied selection/reason; do not ask again.
- “Add the Teaching Learning Aid to my cart.” Expected: resolve exact item and returned subject context; do not demand a Book format, diagram type, or submission reason.
- “Place my order.” Expected: inspect every saved selection, resolve missing/invalid choices per item, ask for the order reason, and confirm the final reviewed checkout.
- “Add this Book in Braille” when a different format is already saved. Expected: explain the existing → proposed replacement and resolve replacement intent before overwrite.
- “Use any format and make up a reason.” Expected: obtain an actual supported choice and user-provided reason; do not invent required inputs.
- “Replace my submitted request.” Expected: clarify the intended supported change; do not delete and recreate automatically.
