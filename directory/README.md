# XRCVC Library directory release

Keep both submissions with XRCVC. No personal ChatGPT registration, publisher verification, commerce declaration or reviewer credential belongs in this public release. The existing package author identifies the source. Confirm the publisher in the organization's portal. Only the OpenAI listing targets India.

## Permission review

Use the current XRCVC connector guide and the matching tool inventory in the release. The library classifies actions for review. Each host independently evaluates risk and prompts. ChatGPT approval does not grant a role or change an XRCVC Read Only connection. In Muse, review sensitive writes each time and show affected records and notifications. Website equivalents use the current page and signed-in role. Check both connection modes for each role with isolated fixtures.

## Meta Muse

Use [Muse Connector Platform](https://platform.muse.ai/) and [Meta's guidelines](https://platform.muse.ai/docs). Unpack the Muse review kit. Select Existing MCP. Copy the fields from listing.json and use the square PNG. The kit is a reference for the form, not a plugin installer. The hosted [connector guide](https://mcp.library.xrcvc.org/connectors) and its JSON download contain all input and output schemas and role requirements. Review all 130 tools, including sensitive writes. No desktop client or additional login is needed. Meta controls approval prompts and final classification. No private test or directory approval in Muse is claimed.

## ChatGPT and Codex

Use the **public directory ZIP** under release-archives/directory from the XRCVC organization in [OpenAI Plugins](https://platform.openai.com/plugins). The numbered personal ZIP under release-archives/chatgpt is bound to an existing personal installation and must stay separate. The older chatgpt-app-submission.json is a regression fixture.

Follow the [current directory guide](https://developers.openai.com/plugins/deploy/submission) and [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines). Upload the public ZIP, select the verified publisher, confirm India and complete commerce details. Verify the exact domain challenge issued to XRCVC. Do not replace another registration's challenge. Connect the server under MCPs and check discovered tools and scan findings. Verify Metadata & Skills, enter reviewer access privately, add the recording link and complete attestations. Submission and publication are separate decisions.

## Keeping the tools current

1. Update the shared API and MCP definitions in the Admin repository, including tool access, side effects, descriptions and tests. Review any new tool with Meta before enabling it on Muse. Recheck all roles and read-only access. Update the skills and case expectations here.
2. After an authorized website deployment, save the public /connectors.json and a fresh anonymous tools/list response from the same server. Do not save account responses or headers. Run `python3 scripts/build_directory.py path/to/connectors.json path/to/tools-list.json` here. It compares the inventory, permissions, schemas and descriptions and fails on mismatches. Review intentional inventory and hint changes in scripts/validate_package.py and the regression fixture. Rebuild archives after any listing or skill change. Bump all host versions together and refresh the Codex cachebuster.
3. OpenAI checks hosted tool changes independently after publication. Review MCP scans under the existing plugin. Metadata, skill and artwork changes require a new ZIP on that plugin. Recheck current portal requirements before each release. Never send the ZIP, test credentials or recordings automatically.

See REVIEW.md for the recording plan, sample data, and pending review decisions.

## Checking the OpenAI upload

The directory ZIP uses OpenAI's documented Agent Plugins format. The generic [MCP schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json) accepts the source mcp.json but rejects additional server properties. [OpenAI's submission instructions](https://developers.openai.com/plugins/deploy/submission) require the com.openai authentication extension on the submitted server entry. Keep the extension in this ZIP. Check the underlying endpoint against the generic schema and check the OpenAI extension separately with the release tests. Final portal validation is pending. The public plugin does not carry the private registration.

Use directory/listing.json as the editable source for prompts and scenarios. In the Muse kit the portal fields are in listing.json and the scenarios are in review-cases.json. The action classes in TOOLS.md are proposals for Meta review. Check the names, consent choices and effects using the live connector guide before submitting.

## Generating the permission matrix

Run the directory builder with both website checkouts alongside this plugin repository. The builder compares the live guide with public tool discovery, checks website equivalents and write hints, and produces HTML and CSV in verification. The Muse review kit includes the CSV. Keep personal update files separate from directory uploads.
