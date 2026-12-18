#!/usr/bin/env python3
"""Validate the portable and host-specific XRCVC Library plugin package."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = REPO_ROOT / "plugins" / "xrcvclibrary"
EXPECTED_SKILLS = {
    "public-catalog",
    "member-transactions",
    "admin-transactions",
    "admin-reports",
    "xrcvc-tasks-activity",
    "xrcvc-library-introduction",
    "xrcvc-library-documentation",
    "request-history",
    "order-history",
    "admin-member-directory",
    "member-archives",
    "admin-archives",
    "admin-catalog-management",
    "xrcvc-settings-management",
    "admin-maintenance",
}
EXPECTED_CHATGPT_TOOLS = {
    "get_admin_catalog_item",
    "get_admin_manual",
    "get_member_manual",
    "get_member_profile",
    "list_admin_profiles",
    "get_admin_profile",
    "list_admin_membership_ids",
    "get_admin_membership_id",
    "list_admin_profiles_as_markdown",
    "list_admin_membership_ids_as_markdown",
    "get_admin_manual_section",
    "get_admin_sitemap",
    "get_api_output_as_markdown",
    "get_authenticated_identity",
    "get_catalog_statistics",
    "get_combined_reports",
    "get_library_openapi_schema",
    "get_llms_full_txt",
    "get_llms_txt",
    "get_admin_cart",
    "get_admin_order",
    "get_admin_order_history",
    "get_admin_request",
    "get_admin_request_history",
    "get_member_cart",
    "get_member_catalog_item",
    "get_member_manual_section",
    "get_member_recent_activity",
    "get_member_recent_activity_as_markdown",
    "get_member_sitemap",
    "get_member_order",
    "get_member_order_history",
    "get_public_api_output_as_markdown",
    "get_report",
    "get_report_table",
    "get_member_request",
    "get_member_request_history",
    "get_taxonomy_item",
    "list_admin_books",
    "list_admin_catalog",
    "list_admin_catalog_as_markdown",
    "list_admin_carts",
    "list_admin_manual_headings",
    "list_admin_manual_sections",
    "list_admin_orders",
    "list_admin_archived_orders",
    "list_admin_archived_orders_as_markdown",
    "list_admin_orders_as_markdown",
    "list_admin_requests",
    "list_admin_archived_requests",
    "list_admin_archived_requests_as_markdown",
    "list_admin_requests_as_markdown",
    "list_admin_tactile_diagrams",
    "list_admin_tasks",
    "list_admin_tasks_as_markdown",
    "list_admin_teaching_learning_aids",
    "list_all_taxonomies",
    "list_library_api_endpoints",
    "list_member_books",
    "list_member_catalog",
    "list_member_catalog_as_markdown",
    "list_member_manual_headings",
    "list_member_manual_sections",
    "list_member_orders",
    "list_member_archived_orders",
    "list_member_archived_orders_as_markdown",
    "list_member_orders_as_markdown",
    "list_member_requests",
    "list_member_archived_requests",
    "list_member_archived_requests_as_markdown",
    "list_member_requests_as_markdown",
    "list_member_tactile_diagrams",
    "list_member_tasks",
    "list_member_tasks_as_markdown",
    "list_member_teaching_learning_aids",
    "list_reports",
    "list_admin_recycle_bin",
    "get_admin_recycle_bin_totals",
    "get_member_archive_totals",
    "get_admin_archive_totals",
    "list_taxonomy_collection",
    "list_taxonomy_family",
    "mcp_endpoint_mcp_get",
}
MUTATION_TOOL_NAMES = {
    "create_admin_catalog_item", "update_admin_catalog_item", "delete_admin_catalog_item",
    "create_admin_taxonomy_item", "update_admin_taxonomy_item", "delete_admin_taxonomy_item",
    "create_admin_user", "update_admin_user", "delete_admin_user", "update_member_profile",
    "create_admin_membership_id", "update_admin_membership_id", "delete_admin_membership_id",
    "create_admin_membership_profile", "update_admin_membership_profile", "delete_admin_membership_profile",
    "add_member_cart_item", "remove_member_cart_item", "clear_member_cart",
    "add_admin_cart_item", "remove_admin_cart_item", "clear_admin_cart",
    "create_member_request", "create_admin_request", "update_admin_request", "delete_admin_request",
    "create_member_order", "create_admin_order", "update_admin_order", "delete_admin_order",
    "update_accessibility_settings", "update_report_defaults", "update_developer_settings", "update_ai_settings",
    "bulk_import_admin_catalog", "bulk_import_admin_taxonomy", "bulk_import_admin_membership_ids",
    "restore_admin_recycle_bin_items", "delete_admin_recycle_bin_items",
    
    "bulk_delete_admin_catalog", "bulk_delete_admin_taxonomy",
    "bulk_delete_admin_requests", "bulk_delete_admin_orders", "bulk_delete_admin_cart_items",
    "delete_admin_report_data", "rebuild_admin_report_data", "classify_admin_archives",
}
DESTRUCTIVE_TOOL_NAMES = {
    name
    for name in MUTATION_TOOL_NAMES
    if name.startswith(("restore_", "update_", "delete_", "remove_", "clear_", "bulk_", "rebuild_", "classify_"))
} | {
    "create_member_request", "create_admin_request", "create_admin_user",
    "add_member_cart_item", "add_admin_cart_item",
    "create_member_order", "create_admin_order",
}
EXPECTED_CHATGPT_TOOLS |= MUTATION_TOOL_NAMES
MCP_URL = "https://mcp.library.xrcvc.org/mcp/authorize"
WEBSITE_URL = "https://library.xrcvc.org"
PRIVACY_URL = "https://console.library.xrcvc.org/privacy-policy"
TERMS_URL = "https://console.library.xrcvc.org/terms-of-service"
SUPPORT_URL = "https://console.library.xrcvc.org/plugin-support"
DEVELOPER_NAME = "Xavier's Resource Centre for the Visually Challenged"
MARKETPLACE_DEVELOPER_NAME = "Varun Manoj Kumar"


def load_json(path: Path) -> dict:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise AssertionError(f"{path.relative_to(REPO_ROOT)} is not valid JSON: {error}") from error
    assert isinstance(payload, dict), f"{path.relative_to(REPO_ROOT)} must contain an object"
    return payload


def require_file(path: Path) -> None:
    assert path.is_file(), f"missing {path.relative_to(REPO_ROOT)}"


def validate_skill(skill_dir: Path) -> None:
    skill_name = skill_dir.name
    skill_file = skill_dir / "SKILL.md"
    metadata_file = skill_dir / "agents" / "openai.yaml"
    require_file(skill_file)
    require_file(metadata_file)

    skill_text = skill_file.read_text(encoding="utf-8")
    metadata_text = metadata_file.read_text(encoding="utf-8")
    assert skill_text.startswith("---\n"), f"{skill_name} is missing YAML frontmatter"
    assert re.search(rf"^name:\s*{re.escape(skill_name)}\s*$", skill_text, re.MULTILINE), f"{skill_name} frontmatter name mismatch"
    assert re.search(r"^description:\s*\S", skill_text, re.MULTILINE), f"{skill_name} needs a description"
    assert "TODO" not in skill_text, f"{skill_name} contains unfinished TODO text"
    assert f"${skill_name}" in metadata_text, f"{skill_name} default prompt must name the skill"
    assert MCP_URL in metadata_text, f"{skill_name} dependency URL mismatch"
    assert 'value: "xrcvc-library"' in metadata_text, f"{skill_name} MCP dependency name mismatch"
    assert 'icon_small: "./assets/xrcvc-library-icon.png"' in metadata_text, f"{skill_name} small icon mismatch"
    assert 'icon_large: "./assets/xrcvc-library-logo.png"' in metadata_text, f"{skill_name} large icon mismatch"
    assert 'brand_color: "#E8601C"' in metadata_text, f"{skill_name} brand color mismatch"
    for asset_name in ("xrcvc-library-icon.png", "xrcvc-library-logo.png"):
        asset = skill_dir / "assets" / asset_name
        require_file(asset)
        assert asset.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), f"{skill_name} {asset_name} is not a PNG"


def validate() -> None:
    submission_text = (REPO_ROOT / "SUBMISSION.md").read_text(encoding="utf-8")
    assert submission_text.count("Expected:") >= 3, "submission needs at least three negative prompt expectations"
    assert "## Positive test prompts" in submission_text, "submission needs positive test prompts"
    positive_section = submission_text.split("## Positive test prompts", 1)[1].split("## Negative", 1)[0]
    assert len(re.findall(r"^\d+\. ", positive_section, re.MULTILINE)) >= 5, "submission needs five positive prompts"

    chatgpt_submission = load_json(REPO_ROOT / "chatgpt-app-submission.json")
    assert chatgpt_submission.get("$schema") == "https://developers.openai.com/apps-sdk/schemas/chatgpt-app-submission.v1.json"
    assert chatgpt_submission.get("schema_version") == 1
    app_info = chatgpt_submission.get("app_info", {})
    assert app_info.get("display_name") == "XRCVC Library"
    assert DEVELOPER_NAME in str(app_info.get("description", "")), "ChatGPT description must use the official XRCVC organization name"
    assert len(str(app_info.get("subtitle", ""))) <= 30, "ChatGPT subtitle must be at most 30 characters"
    assert app_info.get("category") == "EDUCATION"
    submission_tools = chatgpt_submission.get("tools", {})
    assert set(submission_tools) == EXPECTED_CHATGPT_TOOLS, "ChatGPT submission tool inventory mismatch"
    for tool_name, tool in submission_tools.items():
        expected_annotations = {
            "readOnlyHint": tool_name not in MUTATION_TOOL_NAMES,
            "openWorldHint": False,
            "destructiveHint": tool_name in DESTRUCTIVE_TOOL_NAMES,
        }
        assert tool.get("annotations") == expected_annotations, f"{tool_name} ChatGPT annotations mismatch"
        justifications = tool.get("justifications", {})
        assert all(
            isinstance(justifications.get(key), str) and justifications[key].strip()
            for key in (
                "read_only_justification",
                "open_world_justification",
                "destructive_justification",
            )
        ), f"{tool_name} needs all ChatGPT hint justifications"
    assert len(chatgpt_submission.get("test_cases", [])) == 10, "ChatGPT submission needs exactly ten positive tests"
    assert len(chatgpt_submission.get("negative_test_cases", [])) == 5, "ChatGPT submission needs exactly five negative tests"

    for asset in (
        PLUGIN_ROOT / "assets" / "xrcvc-library-icon.png",
        PLUGIN_ROOT / "assets" / "xrcvc-library-logo.png",
        PLUGIN_ROOT / "assets" / "xrcvc-and-xavier-logo.png",
    ):
        require_file(asset)
        assert asset.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), f"{asset.name} is not a PNG"

    codex = load_json(PLUGIN_ROOT / ".codex-plugin" / "plugin.json")
    portable = load_json(PLUGIN_ROOT / "plugin.json")
    portable_mcp = load_json(PLUGIN_ROOT / "mcp.json")
    native_mcp = load_json(PLUGIN_ROOT / ".mcp.json")
    claude = load_json(PLUGIN_ROOT / ".claude-plugin" / "plugin.json")
    codex_marketplace = load_json(REPO_ROOT / ".agents" / "plugins" / "marketplace.json")
    claude_marketplace = load_json(REPO_ROOT / ".claude-plugin" / "marketplace.json")

    manifests = (codex, portable, claude)
    assert all(item.get("name") == "xrcvclibrary" for item in manifests), "plugin name mismatch"
    release_version = str(portable.get("version", ""))
    assert re.fullmatch(
        r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?",
        release_version,
    ), "portable plugin version must be a semantic release version without build metadata"
    assert claude.get("version") == release_version, "Claude plugin base version must match the portable plugin"
    gemini = load_json(PLUGIN_ROOT / "gemini-extension.json")
    assert gemini["name"] == PLUGIN_ROOT.name
    assert gemini["version"] == release_version
    assert gemini["mcpServers"] == {"xrcvc-library": {"httpUrl": "https://mcp.library.xrcvc.org/mcp/authorize"}}

    assert re.fullmatch(
        rf"{re.escape(release_version)}\+codex\.[0-9]{{14}}",
        str(codex.get("version", "")),
    ), "ChatGPT/Codex plugin base version must match the portable plugin and include one cachebuster"
    assert portable.get("$schema") == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    assert codex.get("repository") == portable.get("repository") == "https://github.com/Varunmanoj/XRCVC-Library-Plugin"
    assert all(item.get("author", {}).get("name") == DEVELOPER_NAME for item in manifests), "developer name mismatch"
    assert DEVELOPER_NAME in submission_text, "submission materials must use the official XRCVC organization name"
    assert portable_mcp.get("$schema") == "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"
    assert set(portable).issubset({"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"})

    codex_interface = codex.get("interface", {})
    assert codex.get("homepage") == SUPPORT_URL
    assert codex_interface.get("category") == "Education"
    assert codex_interface.get("developerName") == MARKETPLACE_DEVELOPER_NAME
    assert codex_interface.get("websiteURL") == WEBSITE_URL
    assert codex_interface.get("privacyPolicyURL") == PRIVACY_URL
    assert codex_interface.get("termsOfServiceURL") == TERMS_URL
    assert codex_interface.get("composerIcon") == "./assets/xrcvc-library-icon.png"
    assert codex_interface.get("logo") == "./assets/xrcvc-library-logo.png"
    assert codex_interface.get("logoDark") == "./assets/xrcvc-library-logo.png"
    assert codex_interface.get("screenshots") == []
    assert portable.get("homepage") == SUPPORT_URL
    assert portable.get("extensions", {}).get("org.xrcvc.library") == {
        "websiteURL": WEBSITE_URL,
        "privacyPolicyURL": PRIVACY_URL,
        "termsOfServiceURL": TERMS_URL,
        "supportURL": SUPPORT_URL,
    }
    assert claude.get("homepage") == SUPPORT_URL

    assert native_mcp["mcpServers"]["xrcvc-library"]["url"] == MCP_URL
    assert portable_mcp["mcpServers"]["xrcvc-library"] == {"type": "streamable-http", "url": MCP_URL}
    assert codex.get("mcpServers") == "./.mcp.json"
    assert claude.get("mcpServers") == "./.mcp.json"

    skill_dirs = {path.name for path in (PLUGIN_ROOT / "skills").iterdir() if path.is_dir()}
    assert skill_dirs == EXPECTED_SKILLS, f"expected exactly fifteen skills, found {sorted(skill_dirs)}"
    for skill_name in sorted(EXPECTED_SKILLS):
        validate_skill(PLUGIN_ROOT / "skills" / skill_name)

    member_transactions = (PLUGIN_ROOT / "skills" / "member-transactions" / "SKILL.md").read_text(encoding="utf-8")
    admin_transactions = (PLUGIN_ROOT / "skills" / "admin-transactions" / "SKILL.md").read_text(encoding="utf-8")
    for skill_name, skill_text in (
        ("member-transactions", member_transactions),
        ("admin-transactions", admin_transactions),
    ):
        for field_name in (
            "requestedFor",
            "openedBy",
            "createdOnBehalfOfSomeoneElse",
            "disabilityType",
            "orderHistory",
            "orderReason",
            "requestIds",
        ):
            assert field_name in skill_text, f"{skill_name} must explain the current transaction schema field {field_name}"
        assert "`openedAt`" in skill_text and "never invent" in skill_text, f"{skill_name} must prohibit an invented openedAt field"
    assert "get_member_cart" in member_transactions, "member-transactions must cover structured cart output"
    assert "get_member_profile" in member_transactions, "member-transactions must cover the self-scoped member profile"
    assert "UID-redacted" in member_transactions, "member-transactions must expect UID-redacted output"
    assert "/requests/member" in member_transactions and "/orders/member" in member_transactions
    assert "/requests/admin" in admin_transactions and "/orders/admin" in admin_transactions and "/carts/admin" in admin_transactions
    assert "memberRequestUrl" in member_transactions and "adminRequestUrl" in admin_transactions
    assert "Cart records are saved selections" in member_transactions, "member-transactions must distinguish carts from transactions"
    assert "if requestability is later restored" in member_transactions, "member-transactions must cover reverse requestability refresh"
    assert "A fresh call clears a blocked state" in admin_transactions, "admin-transactions must cover reverse requestability refresh"
    for tool_name in (
        "add_member_cart_item", "remove_member_cart_item", "clear_member_cart",
        "create_member_request", "create_member_order",
    ):
        assert tool_name in member_transactions, f"member-transactions must explain {tool_name}"
    for tool_name in (
        "add_admin_cart_item", "remove_admin_cart_item", "clear_admin_cart",
        "create_admin_request", "update_admin_request", "delete_admin_request",
        "create_admin_order", "update_admin_order", "delete_admin_order",
        "bulk_delete_admin_requests", "bulk_delete_admin_orders", "bulk_delete_admin_cart_items",
    ):
        assert tool_name in admin_transactions, f"admin-transactions must explain {tool_name}"
    assert "Staff must never call these tools" in admin_transactions
    assert "fresh explicit confirmation" in member_transactions and "fresh explicit confirmation" in admin_transactions
    for skill_name, skill_text in (
        ("member-transactions", member_transactions),
        ("admin-transactions", admin_transactions),
    ):
        assert "confirmPartialOrder=true" in skill_text, f"{skill_name} must document partial-order confirmation"
        assert "confirmedSkippedItems" in skill_text, f"{skill_name} must bind confirmation to exact skipped items"
        assert "removed from the cart" in skill_text, f"{skill_name} must report skipped-item cart removal"
        assert "do not perform polling" in skill_text, f"{skill_name} must prohibit continuous availability lookups"
        assert "itemized **Requested items** confirmation" in skill_text, f"{skill_name} must require itemized order confirmation"
        assert "catalog item name and type" in skill_text, f"{skill_name} must report actual requested catalog items"
        assert "Book format or Tactile Diagram type" in skill_text, f"{skill_name} must report request options"
        assert "pre-submit cart alone" in skill_text, f"{skill_name} must verify the server-created result"
        assert "excluded from the order" in skill_text, f"{skill_name} must explain blocked-item exclusion"
        assert "remaining requestable items" in skill_text, f"{skill_name} must ask before partial checkout"
    assert "contact XRCVC admin staff" in member_transactions, "member-transactions must offer member assistance"
    assert "specific returned administrative reason" in admin_transactions, "admin-transactions must report blocked causes"
    for name, skill_text in (
        ("member-transactions", member_transactions),
        ("admin-transactions", admin_transactions),
    ):
        assert "Default to the active view" in skill_text, f"{name} must define the bare-list active default"
        assert "active_only=true" in skill_text, f"{name} must use the server-side active filter"
        assert "active_only=false" in skill_text, f"{name} must define the explicit all/non-archived override"
        assert "Books with `status=issued`" in skill_text, f"{name} must retain issued Books in explicit non-archived views"
        assert "Never infer archive state from `completedDate`" in skill_text, f"{name} must keep completion and archive state separate"
        assert "only when the user explicitly names that exact lifecycle status" in skill_text, f"{name} must avoid implicit status filtering"
    transaction_scope_question = (
        "Do you want the cart, requests, or orders for your logged-in Membership ID, "
        "or the complete role-authorized Admin list for all Membership IDs?"
    )
    for skill_name, skill_text in (
        ("member-transactions", member_transactions),
        ("admin-transactions", admin_transactions),
    ):
        assert transaction_scope_question in skill_text, f"{skill_name} must use the exact transaction scope question"
        assert "If `/auth/me` reports **Member**" in skill_text, f"{skill_name} must route Members without asking"
        assert "do not call a Member or Admin cart/request/order tool" in skill_text, (
            f"{skill_name} must not fetch transaction data before a privileged-role scope choice"
        )
    for required_admin_name_contract in (
        "requestedFor.fullName (requestedFor.membershipId)",
        "openedBy.fullName (openedBy.membershipId)",
        "does not define a separate `displayName` field",
        "Never make a separate profile or Membership ID directory call",
        "Do not treat `addedByName` as the cart owner's name",
        "Present every cart owner as `fullName (membershipId)`",
    ):
        assert required_admin_name_contract in admin_transactions, (
            f"admin-transactions must preserve the name contract: {required_admin_name_contract}"
        )
    request_history = (PLUGIN_ROOT / "skills" / "request-history" / "SKILL.md").read_text(encoding="utf-8")
    order_history = (PLUGIN_ROOT / "skills" / "order-history" / "SKILL.md").read_text(encoding="utf-8")
    assert "get_member_request_history" in request_history and "get_admin_request_history" in request_history
    assert "collectionLocation" in request_history and "UID fields" in request_history
    assert "adminName (adminMembershipId)" in request_history
    assert "requestedFor.fullName (requestedFor.membershipId)" in request_history
    assert "do not make a separate directory lookup" in request_history
    assert "get_member_order_history" in order_history and "get_admin_order_history" in order_history
    for field_name in ("orderHistory", "requestId", "requestPreviousStatus", "requestStatus", "requests", "adminMembershipId"):
        assert field_name in order_history, f"order-history must explain {field_name}"
    assert "adminName (adminMembershipId)" in order_history
    assert "requestedFor.fullName (requestedFor.membershipId)" in order_history
    assert "do not make a separate directory lookup" in order_history
    admin_name_skills = (
        admin_transactions,
        request_history,
        order_history,
        (PLUGIN_ROOT / "skills" / "admin-reports" / "SKILL.md").read_text(encoding="utf-8"),
        (PLUGIN_ROOT / "skills" / "admin-member-directory" / "SKILL.md").read_text(encoding="utf-8"),
        (PLUGIN_ROOT / "skills" / "xrcvc-tasks-activity" / "SKILL.md").read_text(encoding="utf-8"),
        (PLUGIN_ROOT / "skills" / "public-catalog" / "SKILL.md").read_text(encoding="utf-8"),
        (PLUGIN_ROOT / "skills" / "xrcvc-library-introduction" / "SKILL.md").read_text(encoding="utf-8"),
    )
    for skill_text in admin_name_skills:
        assert "Full Name (Membership ID)" in skill_text
        assert "Full name unavailable (Membership ID)" in skill_text
    member_directory = (PLUGIN_ROOT / "skills" / "admin-member-directory" / "SKILL.md").read_text(encoding="utf-8")
    for tool_name in (
        "get_authenticated_identity", "list_admin_profiles_as_markdown", "get_admin_profile",
        "list_admin_membership_ids_as_markdown", "get_admin_membership_id",
    ):
        assert tool_name in member_directory, f"admin-member-directory must explain {tool_name}"
    assert "Staff" in member_directory and "Developer" in member_directory
    assert "Membership ID reservation" in member_directory and "shared profile" in member_directory
    for tool_name in (
        "create_admin_user", "update_admin_user", "delete_admin_user",
        "create_admin_membership_id", "update_admin_membership_id", "delete_admin_membership_id",
        "create_admin_membership_profile", "update_admin_membership_profile", "delete_admin_membership_profile",
        "bulk_import_admin_membership_ids",
    ):
        assert tool_name in member_directory, f"admin-member-directory must explain {tool_name}"
    catalog_management = (PLUGIN_ROOT / "skills" / "admin-catalog-management" / "SKILL.md").read_text(encoding="utf-8")
    for tool_name in (
        "create_admin_catalog_item", "update_admin_catalog_item", "delete_admin_catalog_item",
        "create_admin_taxonomy_item", "update_admin_taxonomy_item", "delete_admin_taxonomy_item",
        "bulk_import_admin_catalog", "bulk_import_admin_taxonomy",
    ):
        assert tool_name in catalog_management, f"admin-catalog-management must explain {tool_name}"
    assert "Staff deletion is forbidden" in catalog_management
    settings_management = (PLUGIN_ROOT / "skills" / "xrcvc-settings-management" / "SKILL.md").read_text(encoding="utf-8")
    for tool_name in (
        "update_accessibility_settings", "update_report_defaults",
        "update_developer_settings", "update_ai_settings", "update_member_profile",
    ):
        assert tool_name in settings_management, f"xrcvc-settings-management must explain {tool_name}"
    assert "Omit any optional target Membership ID" in settings_management
    admin_maintenance = (PLUGIN_ROOT / "skills" / "admin-maintenance" / "SKILL.md").read_text(encoding="utf-8")
    for tool_name in (
        "bulk_delete_admin_requests", "bulk_delete_admin_orders", "bulk_delete_admin_cart_items",
        "delete_admin_report_data", "rebuild_admin_report_data", "classify_admin_archives",
    ):
        assert tool_name in admin_maintenance, f"admin-maintenance must explain {tool_name}"
    assert "fresh explicit confirmation" in admin_maintenance
    member_archives = (PLUGIN_ROOT / "skills" / "member-archives" / "SKILL.md").read_text(encoding="utf-8")
    admin_archives = (PLUGIN_ROOT / "skills" / "admin-archives" / "SKILL.md").read_text(encoding="utf-8")
    assert "get_member_archive_totals" in member_archives and "pageInfo.totalItems" in member_archives
    assert "get_admin_archive_totals" in admin_archives and "pageInfo.totalItems" in admin_archives
    assert all(name in admin_maintenance for name in ("get_admin_recycle_bin_totals", "totalEntries", "totalRecords"))

    introduction = (PLUGIN_ROOT / "skills" / "xrcvc-library-introduction" / "SKILL.md").read_text(encoding="utf-8")
    for tool_name in (
        "list_member_archived_requests_as_markdown", "list_member_archived_orders_as_markdown",
        "list_member_archived_requests", "list_member_archived_orders",
    ):
        assert tool_name in member_archives, f"member-archives must explain {tool_name}"
    for tool_name in (
        "list_admin_archived_requests_as_markdown", "list_admin_archived_orders_as_markdown",
        "list_admin_archived_requests", "list_admin_archived_orders",
    ):
        assert tool_name in admin_archives, f"admin-archives must explain {tool_name}"
    for archive_skill in (member_archives, admin_archives):
        for field_name in ("isArchived", "archivedAt", "archiveEligibleDate", "archivedBy"):
            assert field_name in archive_skill, f"archive skill must explain {field_name}"
        assert "Never" in archive_skill and "status=archived" in archive_skill
    assert "membership_id" in admin_archives
    assert "Full Name (Membership ID)" in admin_archives
    assert "Full name unavailable (Membership ID)" in admin_archives
    for tool_name in (
        "list_member_archived_requests_as_markdown", "list_member_archived_orders_as_markdown",
        "list_admin_archived_requests_as_markdown", "list_admin_archived_orders_as_markdown",
    ):
        assert tool_name in introduction, f"introduction must explain {tool_name}"
    for field_name in ("isArchived", "archivedAt", "archiveEligibleDate", "archivedBy"):
        assert field_name in introduction, f"introduction must explain {field_name}"
    assert "status=archived" in introduction
    assert "membership_id" in introduction
    assert "## How users can ask about requests and orders" in introduction
    assert "List my requests and their statuses" in introduction
    assert "Show all my non-archived requests, including completed ones" in introduction
    assert "Show my archived requests" in introduction
    assert "The user does not need to say active" in introduction
    assert "## Transactional email behavior" in introduction
    for email_contract_text in (
        "ZeptoMail",
        "Standalone request creation",
        "combined order email",
        "Cart-only add, remove, and clear operations",
        "Developer Mode",
        "emailDelivery",
        "not asynchronous ZeptoMail provider acceptance",
    ):
        assert email_contract_text in introduction, f"introduction must explain {email_contract_text}"

    codex_entry = codex_marketplace["plugins"][0]
    assert codex_marketplace.get("name") == "xrcvc-library"
    assert codex_entry.get("name") == "xrcvclibrary"
    assert codex_entry.get("source", {}).get("path") == "./plugins/xrcvclibrary"
    assert codex_entry.get("policy") == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
    assert codex_entry.get("category") == "Education"

    claude_entry = claude_marketplace["plugins"][0]
    assert claude_marketplace.get("name") == "xrcvc-library"
    assert claude_entry.get("name") == "xrcvclibrary"
    assert claude_entry.get("source") == "./plugins/xrcvclibrary"
    assert claude_entry.get("homepage") == SUPPORT_URL
    assert claude_entry.get("category") == "Education"
    assert claude_marketplace.get("version") == release_version, "Claude marketplace version must match the portable plugin"
    assert claude_entry.get("version") == release_version, "Claude marketplace plugin version must match the portable plugin"
    assert claude_marketplace.get("owner", {}).get("name") == DEVELOPER_NAME
    assert claude_entry.get("author", {}).get("name") == DEVELOPER_NAME
    assert claude.get("repository") == claude_entry.get("repository") == "https://github.com/Varunmanoj/XRCVC-Library-Plugin"

    app_manifest = PLUGIN_ROOT / ".app.json"
    if app_manifest.exists():
        app_payload = load_json(app_manifest)
        app = app_payload.get("apps", {}).get("xrcvc-library", {})
        assert str(app.get("id", "")).startswith("plugin_asdk_app_"), ".app.json must contain the registered ChatGPT MCP connection ID"
        assert codex.get("apps") == "./.app.json", "Codex manifest must reference an existing .app.json"
    else:
        assert "apps" not in codex, "Codex manifest must not reference a missing .app.json"


if __name__ == "__main__":
    try:
        validate()
    except AssertionError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("XRCVC Library plugin package validation passed.")
