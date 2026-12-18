# XRCVC Library Agent Plugin

See the [ChatGPT directory and Meta Muse release guide](directory/README.md) for the two submission packages.

`xrcvclibrary` is the open-source **XRCVC Library** agent plugin. XRCVC is Xavier's Resource Centre for the Visually Challenged, an integral department of St. Xavier's College, Mumbai. The plugin connects supported AI hosts to the XRCVC Library MCP server and adds fifteen focused skills for public catalog research; member and Admin transactions; archives and histories; catalog/taxonomy management; user and Membership ID administration; settings and maintenance; reports; tasks/activity; orientation; and documentation guidance.

![XRCVC Library logo](plugins/xrcvclibrary/assets/xrcvc-library-logo.png)

## Connection permissions

[Filter the permission matrix](verification/tool-permissions-1.0.15.html) or [download CSV](verification/tool-permissions-1.0.15.csv).

XRCVC checks your role and access choice on each protected action. Your assistant decides when to ask for approval. ChatGPT’s **Allow read-only tools** can still ask about changes. XRCVC **Read Only** blocks them. Choose **Read and Write** only when needed. A skill can guide both a lookup and a change. Opening a skill grants no additional access.

The [shared permission guide](https://mcp.library.xrcvc.org/connectors) covers ChatGPT, Claude, Codex, Gemini CLI, Meta Muse and matching website actions. It lists 83 reads, three routine personal edits and 44 sensitive writes. The library asks assistants to review the exact target, changes and notification effects before a sensitive write. Even a routine edit may replace a saved choice. Host risk ratings can differ.


Choose Read only for lookups or allow changes within your role. Disconnect and reconnect to switch. The [connector guide](https://mcp.library.xrcvc.org/connectors) documents individual tools for all hosts, including Meta Muse.

## Catalog and order entry

The skills ask for missing details for each book, tactile diagram or teaching learning aid. When placing an order, they use valid saved choices, ask about incomplete items, collect one reason for the whole order and show the cart for confirmation.

The shared [Admin Catalog Management skill](plugins/xrcvclibrary/skills/admin-catalog-management/SKILL.md) lists the 32 fields available across Books, Teaching Learning Aids and Tactile Diagrams.

## What is included

- OpenAI/Codex plugin metadata and a repository-local marketplace.
- Agent Plugins 1.0 portable manifests.
- Claude plugin and marketplace metadata for Claude.ai, Claude Desktop, Cowork, and Claude Code.
- Gemini CLI extension metadata that loads the same fifteen skills and the existing OAuth connector.
- One OAuth 2.1 Streamable HTTP MCP connection.
- Fifteen focused skills: `public-catalog`, `member-transactions`, `admin-transactions`, `member-archives`, `admin-archives`, `admin-member-directory`, `admin-catalog-management`, `xrcvc-settings-management`, `admin-maintenance`, `request-history`, `order-history`, `admin-reports`, `xrcvc-tasks-activity`, `xrcvc-library-introduction`, and `xrcvc-library-documentation`. Together they keep public research separate from role-authorized self-service, administrative CRUD, destructive maintenance, reporting, and lifecycle workflows.
- Explicit XRCVC icon and brand-color metadata for each OpenAI/Codex skill.

The plugin exposes the complete FastMCP 0.2.5 contract: 130 tools, including 47 mutations. Only Staff, Admins and Developers can read the Membership ID directory and the full administrative catalog. Members can review their own profile. Members may add or remove items in their own cart and create requests or orders only for themselves, but cannot mutate Membership ID records. Staff, Admin, and Developer may create and update operational records and act on behalf of members; Staff cannot delete. Admin and Developer may administer users, Membership IDs, catalog deletion, report defaults, and destructive operations, while Developer-only settings and maintenance retain their server-enforced boundary.

The introduction skill also explains the channel-independent ZeptoMail contract. API and MCP mutations retain the website workflows for standalone request creation, combined order submission, request/order status transitions, and documented account events; cart-only changes and Membership ID reservation/profile-only edits remain intentionally email-silent. It distinguishes an authoritative write from asynchronous provider acceptance and preserves the Developer Mode recipient override.

Membership ID is the single protected API identity. OAuth resolves back to that Membership ID for every protected call, and multiple linked verified accounts use the highest role in `developer` > `admin` > `staff` > `member` order. The plugin never asks for the bearer credential in conversation.

## Archive and Recycle Bin access in 1.0.15

| What to ask for | Who can use it |
| --- | --- |
| My archived requests and orders, or my archive totals | Any signed-in role, for its own Membership ID |
| The Admin Archive or totals, library-wide or for one requested-for Membership ID | Staff, Admin, and Developer |
| Recycle Bin entries, grouped details, and separate totals for entries and retained records | Admin and Developer |

The connector enforces the same limits in ChatGPT, Claude, and Gemini CLI. The Recycle Bin is separate from the Archive. Existing restore and permanent-deletion tools still require confirmation of the selected entries.

- **ChatGPT** — use the existing private plugin or upload the [1.0.15 personal plugin ZIP](release-archives/chatgpt/xrcvc-chatgpt-personal-update-1.0.15.zip). If the connected app still shows the old tool list, use **Refresh tools** and start a new chat.
- **Claude** — use the existing XRCVC connector for live tools. Install the [1.0.15 Claude plugin ZIP](release-archives/claude/xrcvc-library-claude-1.0.15.zip) for the updated skills where local plugin upload is supported.
- **Gemini CLI** — unpack the [1.0.15 Gemini extension ZIP](release-archives/gemini/xrcvc-library-gemini-1.0.15.zip) and run `gemini extensions install ./xrcvclibrary` from the containing folder. In Gemini CLI, run `/mcp auth xrcvc-library` if sign-in is needed. Use the XRCVC page for authorization. This is a Gemini CLI extension, not an add-on for the consumer Gemini web chat.

## Authentication

The bundled connection uses OAuth 2.1 at:

```text
https://mcp.library.xrcvc.org/mcp/authorize
```

Public catalog and documentation tools work without authentication. Protected tools launch the host's OAuth flow. The server uses S256 PKCE, dynamic client registration, 15-minute access tokens, rotating 30-day refresh tokens, and the scopes `xrcvc.library offline_access`.

The configured URL also returns RFC 9728 protected-resource metadata on `GET`/`HEAD`, allowing desktop hosts that probe the exact MCP URL before the well-known discovery paths to initialize the plugin consistently. MCP requests continue to use `POST` at the same URL.

MCP initialization publishes the XRCVC Library website plus same-origin 192×192 and 512×512 compact launcher PNGs through `serverInfo.icons`. Compatible clients may display the established St. Xavier's crest and XRCVC eye artwork; the host application retains final control over whether and where it renders server-provided icons.

The plugin never receives or stores access tokens, refresh tokens, or Membership IDs. Authentication state belongs to the host application. Installing the plugin does not itself sign a member in.

### Legacy bearer connection

Clients that cannot use OAuth may connect directly to `https://mcp.library.xrcvc.org/mcp` with an `Authorization: Bearer <Membership ID>` header. Keep that value in the client's local secret or environment configuration. Do not add it to this repository or paste it into an AI conversation.

For Claude Code, a separate personal configuration can use environment expansion:

```json
{
  "mcpServers": {
    "xrcvc-library-legacy": {
      "type": "http",
      "url": "https://mcp.library.xrcvc.org/mcp",
      "headers": {
        "Authorization": "Bearer ${XRCVC_MEMBERSHIP_BEARER}"
      }
    }
  }
}
```

Do not enable the OAuth and legacy definitions together under different names unless duplicate tool listings are acceptable.

## Local installation

### Codex

From the repository root:

```bash
codex plugin marketplace add "$PWD"
codex plugin add xrcvclibrary@xrcvc-library
```

Start a new task after installation so Codex loads the plugin and MCP tools.

### Claude.ai cloud, Claude Desktop, and Cowork

Install the complete plugin when you want both the fifteen XRCVC skills and the remote MCP connector:

1. In Claude, open **Customize → Plugins**.
2. Under **Personal plugins**, select **+ → Add marketplace → Add from a repository**.
3. Enter `https://github.com/Varunmanoj/XRCVC-Library-Plugin`.
4. Open the **XRCVC Library** marketplace and install `xrcvclibrary`.
5. Connect the bundled `xrcvc-library` service when Claude prompts for authorization. Enter the Membership ID only on the XRCVC authorization page.

Because the bundled MCP server is remote and publicly reachable, the connector is available through the same Claude account on Claude.ai, Claude Desktop, Cowork, and supported mobile surfaces. The plugin skills are available in Claude chat and Cowork.

If you want only the MCP tools without the packaged skills, use **Customize → Connectors → + → Add custom connector**, name it **XRCVC Library**, and enter `https://mcp.library.xrcvc.org/mcp/authorize`. Do not install this connector-only configuration alongside the complete plugin unless duplicate tools are acceptable.

Claude's plugin manifest does not currently define a supported local logo field. The XRCVC icon files remain bundled for other plugin hosts and submission use; Claude connector-directory branding is supplied separately through the connector favicon or directory submission.

### Claude Code

```bash
claude plugin marketplace add .
claude plugin install xrcvclibrary@xrcvc-library
```

Run `/reload-plugins`, then `/mcp` and complete the XRCVC OAuth flow when a protected tool is first used.

### ChatGPT registered connection

1. In ChatGPT, enable Developer Mode under **Settings → Apps & Connectors → Advanced settings**.
2. Use the registered **XRCVC Library** development app for `https://mcp.library.xrcvc.org/mcp/authorize`. Its ChatGPT authentication mode is **Mixed** so public catalog tools work anonymously while account tools request OAuth.
3. Choose **Use without an account** for public catalog testing, then complete OAuth once when a protected cart, request, order, task, activity, or report tool requests more access.
4. Validate and reinstall the plugin after any package change.

The ChatGPT website upload includes `.app.json` with the registered XRCVC app identifier (`asdk_app_…`). The plugin page URL uses `plugin_asdk_app_…`; that page identifier is not accepted in the upload’s app field. The ChatGPT archive builder removes only the page prefix and retains the registered app identity and ChatGPT-managed connection; no Membership ID or OAuth token is stored in this repository.

## Access model

| Role | Own cart/request/order mutations | On-behalf create/update | Delete | User/Membership administration | Developer settings/maintenance |
|---|---:|---:|---:|---:|---:|
| Member | Yes, self only | No | Own cart removal/clear only | No | No |
| Staff | Yes | Yes | No | No | No |
| Admin | Yes | Yes | Yes | Yes | No |
| Developer | Yes | Yes | Yes | Yes | Yes |

The MCP server derives the effective role from current XRCVC account data. OAuth scopes never elevate a role. Member cart, request, order, accessibility, Tasks, and Recent Activity operations are self-scoped to the bearer Membership ID for every authenticated role. Admin tools remain separate on-behalf surfaces for Staff, Admin, and Developer, with Staff deletion denied.

## MCP Markdown output

The packaged skills prefer complete MCP Markdown for review and use structured tools for mutations. Named Markdown companions return complete, unpaginated Catalog, Requests, Orders, archives, activity, tasks, user accounts, and Membership ID data. Mutation skills read the relevant current state, enforce role and self/on-behalf boundaries, review exact targets and inputs, require explicit confirmation for destructive or high-impact operations, invoke the dedicated mutation tool, and verify the result through a follow-up read when possible. Tool annotations distinguish read-only, additive, overwriting, and destructive behavior; application authorization remains server-enforced.

The catalog, taxonomy, request, order, archive, and Admin report skills explain the deployed `sort_by` and `sort_order` controls, including name sorting and continuation with the same sort parameters. Admin Reports also covers the separate Catalog Taxonomy Breakdown report and its eight aggregate tables.

## Validation

```bash
python3 scripts/validate_package.py
for skill in plugins/xrcvclibrary/skills/*; do python3 /path/to/skill-creator/scripts/quick_validate.py "$skill"; done
python3 /path/to/plugin-creator/scripts/validate_plugin.py plugins/xrcvclibrary
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the complete release checks.
The marketplace registration checklist and positive/negative review prompts are in [SUBMISSION.md](SUBMISSION.md).

ChatGPT personal plugin upload ZIPs are kept in `release-archives/chatgpt/` for future updates. This archive folder is outside the marketplace's `./plugins/xrcvclibrary` source path, so storing a ZIP there does not change the plugin installed by the Codex desktop app. Other release archives remain local unless explicitly added to the repository.

## Policies and support

- [Privacy Policy](https://console.library.xrcvc.org/privacy-policy)
- [Terms of Service](https://console.library.xrcvc.org/terms-of-service)
- [Plugin Support](https://console.library.xrcvc.org/plugin-support)
- Email: [info@xrcvc.org](mailto:info@xrcvc.org) or [books@xrcvc.org](mailto:books@xrcvc.org)

The OpenAI manifest exposes the Terms URL through `interface.termsOfServiceURL` and uses the Plugin Support page as its documentation `homepage`; OpenAI's submission form receives the same Support URL from [SUBMISSION.md](SUBMISSION.md). The Claude manifest and marketplace entry use Plugin Support as their documented `homepage`. The portable Agent Plugins manifest records the website, privacy, terms, and support URLs under the permitted `org.xrcvc.library` extension namespace.

## License

MIT. See [LICENSE](LICENSE).

## Creation release 1.0.4

All fifteen page/workflow skills reflect the deployed server-confirmed request/order flow. Creation waits for the saved number/link; on-behalf messages identify the person's full name and Membership ID. Orders commit generated requests and submitted-cart removal together, support at most 249 saved items, and preserve carts after a failed save. An uncertain response requires a scoped saved-record check before another attempt. The profile/settings skill covers the self-scoped phone/disability update, and Admin Reports covers Email and Account Security.

Use `python3 scripts/refresh_codex_cachebuster.py` when the bundled plugin-creator cachebuster helper is unavailable, then run `python3 scripts/validate_package.py`, the skill validators and `python3 scripts/validate_live_contract.py <saved-tools-list.json>`. Plugin manifests share base version 1.0.4; the separate deployed MCP server version is 0.2.2. Prepared source and upload archives do not prove that a host has reloaded its installed skills.

## Status-update guidance release 1.0.5

The shared ChatGPT/Codex and Claude skills ask for the exact request/order, offer manual status choices appropriate to the item type, collect required collection/return details or rejection reasons, and offer an optional comment before saving. Books allow In Review, Issued, or Rejected; physical requests also allow Ready and Returned. Overdue is automatic. Orders use Received, In Progress, Partially Fulfilled, Partially Fulfilled Overdue, or Completed, checked against linked request states. History, member-transaction, and introduction skills route update requests to the same guidance. These instructions also apply to compatible clients that load the skill files; a connector-only installation does not load plugin skills.

No Cloud Function or website change is required: existing update tools accept status, fulfillment details, and optional `remarks`. The MCP server remains 0.2.2. Fresh upload archives are prepared separately; installed-host skill reloads must be verified in those hosts.

## Required creation questions release 1.0.6

Shared skills collect missing item selections before cart additions/replacements and individual requests: Book format(s) and Tactile Diagram type come from the selected item's current catalog choices. Even a single available option is offered for acceptance when the user has not selected it. Individual requests require a reason; cart-only saves do not. Orders review every saved item's choices, collect one shared order reason, and require explicit final checkout confirmation. Existing valid answers are retained; unavailable options, missing configuration, ambiguous targets, and unintended replacements stop the write. This release includes the 1.0.5 status/comment guidance. Backend tools and MCP server version 0.2.2 are unchanged. Prepared archives do not establish installed-host reload or remote publication.

## ChatGPT website upload correction for 1.0.6

Use `release-archives/chatgpt/xrcvc-chatgpt-personal-update-1.0.6-with-icon-fixed-identity.zip` for **Upload new version** on the existing XRCVC Library plugin page. The earlier 1.0.3–1.0.6 ChatGPT archives contain the rejected page identifier and should not be selected for a new upload. The corrected archive restores the accepted ChatGPT plugin name and app entry key from the 1.0.2 archive (`dev-6a86fa76513081919da915ed9b23de9b`) while retaining release version 1.0.6, all fifteen current skills and icon assets. The website upload uses the plain release version; its separate Codex distribution keeps its required cachebuster. `chatgpt-upload-identity.json` preserves the accepted identities for future builds. It uses the registered app connection and omits the unused `mcpServers` reference to a file not included in the ChatGPT ZIP.

Rebuild future ChatGPT website uploads with `python3 scripts/build_chatgpt_archive.py release-archives/chatgpt/<filename>.zip`. The builder validates accepted app identifiers, connection references, icon assets, ZIP integrity, skill byte parity and all fifteen skill icon references against the plugin assets before replacing its output. It leaves the Codex and Claude source manifests and distributions unchanged. The corrected identity archive was accepted on the existing ChatGPT website plugin page on 6 October 2026; version 1.0.6 and all fifteen skills persisted after refresh. The plugin icon is retained. ChatGPT still shows generic cube icons in its skill list despite the bundled, documented icon settings and matching assets; that visual issue remains unresolved.
