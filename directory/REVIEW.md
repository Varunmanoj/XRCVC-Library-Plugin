# XRCVC Library review plan

## Before external review

Confirm XRCVC's publishing authority, developer and security contacts, approved artwork, payment declaration, and availability. Confirm Meta's signed-in terms, policies and processing questionnaire. No account credentials, payment attestations, verified identity or video link are supplied here.

Provision an isolated review environment with synthetic data and separate Member, Staff, Admin and Developer identities. Keep it usable throughout review and ongoing testing. Use a dedicated test email destination for notifications. Never give reviewers a production administrator or developer Membership ID. Do not test destructive workflows against real records. Share credentials only through the platform's secure review fields. Indicate which environment each URL and credential belongs to. The supplied public endpoint is production. Confirm the review environment and callback support before submission.

## Demonstration

Use the XRCVC organization's development connection in the intended host. Record a clean window, hide authorization details, enable captions and describe the visible results. Run the five positive and three negative prompts in the review cases. Show the public totals and a book's formats, then use a synthetic Member with a cart containing one available and one blocked item, a ready request and stored archive data. Show that the two archive totals correspond to that member. Demonstrate the directory refusal as Member, the deletion refusal as Staff and unchanged cart after preview. Show the consent choices without showing a credential. Verify playback and access to the hosted recording before supplying its URL. This plan is not a recording.

## Extended Muse review

- As Member with read-only access, verify all writes are absent and a direct write is refused. Reconnect with changes enabled. Choose a specific item, resolve required format or type, review the reason and confirm one request. Verify the saved number and history. For an order, show blocked items and obtain a fresh decision before excluding them. Check the saved order before any retry.
- As Staff, compare the public and administrative versions of a catalog item. Edit a sample item and verify it. Confirm reports, deletion and linked Developer accounts are inaccessible.
- As Admin, test sample account and membership operations, reports and retained sample records. Confirm linked or nonempty IDs are protected. As Developer test configuration and maintenance in isolation. Check all tools against tools.json, including invalid inputs and denials. For consequential operations review and authorize each exact target once. Stop on denial. Change details and confirm a new approval is required.
- The effective role is the highest active verified role linked to the Membership ID. The ID itself authorizes access. Review this trust model with the organization before public distribution, especially when an operator can see other IDs.

## Data handling worksheet

Public tasks use resource descriptions, formats, subject labels and counts. Protected tasks can include identity, contact and disability details, shared profiles, library history, carts, reports and administrative data. Explain why the specific fields are needed and obtain appropriate consent. Results go to the requesting AI provider. The library uses Firebase services for storage and processing. Account or transaction changes may trigger email and device notifications. Verify provider terms, retention, deletion, consent, international transfers, and applicable disclosures with XRCVC before attesting. Disconnecting access does not delete saved library records. Direct privacy and deletion requests to info@xrcvc.org. See the published privacy policy and terms in the listing.

## Verification on 18 December 2026

| Check | Status | Evidence or outstanding work |
| --- | --- | --- |
| Public catalog totals | Passed at server | Anonymous tool returned separate catalog and taxonomy summaries. |
| Two books and first book detail | Passed at server | Two results. The first returned resource type and ID resolved to a record with taxonomies, format count, requestability and catalog link. |
| Member cart, active requests and archive totals | Blocked in host | Requires the organization's test connection and synthetic records. |
| Courier, account password and file conversion prompts | Not run in host | Expect no tool call for all three unsupported requests. |
| Administrative refusals and read-only connection | Passed with local fixtures | Member access to both directories and administrative catalog was denied. The refreshed read-only grant rejected all 47 writes. |
| All eight prompts in the submitting ChatGPT account and an actual Muse session | Not run | Confirm the host's tool choices, rendered answers, confirmations and error handling during private review. |

Use review-cases.json in the Muse kit or review.test_cases under extensions["com.openai"] in the ChatGPT manifest. Full chat transcripts, a hosted recording and reviewer credentials are deliberately absent.
