# Flow Companion

**Learn Frappe and work with records through conversation.** Flow Companion is an independent community project that aims to explain the software in everyday language and to help people create, read, update and delete records (CRUD) within their existing Frappe permissions.

**Available today** — The [alpha release](https://github.com/haydn-stack/flow-companion/releases/tag/v0.2.0-alpha.1) includes a teaching tool with fictional examples. Companion's CRUD tools are still in development. The examples below describe the planned chat experience.

## Working with records (CRUD)

| Operation | What you could ask in Flow | What Companion should do |
| --- | --- | --- |
| **Create** | “Create a lead for Bright Lamps.” | Check for duplicates, preview the new lead and ask for approval before saving. |
| **Read** | “How do we count this bulb in stock?” | Check access to the Item and explain its configured Stock UOM without guessing from the packaging. |
| **Update** | “Change this lead’s status to Contacted.” | Check that the status is valid, show the old and new values, then verify the approved change. |
| **Delete** | “Delete the duplicate test ticket.” | Identify the exact ticket, check delete permission and request explicit confirmation. Stop if the target is ambiguous. |

**Approval never grants extra access.** A salesperson who can edit a ticket may still lack permission to delete it. If a connection drops after saving, Companion should check what was saved before retrying.

### What we tested

In a disposable Frappe site, five fictional users exercised access checks for ERPNext Items and CRM Leads. We tested all four CRUD operations on a synthetic ticket type, including denied actions, expired or reused approvals, revoked roles and simulated retries after a lost response.

The lab replayed model proposals against known test cases. Live chat execution, persistent recovery and changes to real business records remain unverified.

## Learning by example

> **I bought 100 screws. Why are there only 80 on the shelf?**
>
> A Purchase Order records what you ordered. A Purchase Receipt records what arrived. If the supplier delivered 80, the other 20 may still be on their way. Open the linked receipts and compare quantities before changing stock. Has anyone already recorded the second delivery?

## Try it in five minutes

1. Open a fresh Flow conversation on a demo site with a read-only user. Use fictional examples. Keep tools disabled for this exercise.
2. Copy the instructions below the second divider in [SKILL.md](skills/flow-companion/SKILL.md) into your message. Add one question from the table.
3. Check the answer against the last column. Ask a colleague to explain the next step in their own words.

| Try asking | What a good answer includes |
| --- | --- |
| ERPNext — I build 5 lamps with 4 screws each. Explain a BOM like I am ten. | A recipe, 20 screws, and a distinction between required and available stock. |
| CRM — A retailer asked for a catalogue. Is that a sale? | An enquiry can be a Lead. Ask about needs before treating it as a Deal. No confirmed sale. |
| Hinglish — Stock UOM kya hota hai? Ek box mein 12 bulbs hain. | Explain the counting unit. If stock is counted in pieces, 2 such boxes equal 24 pieces. |
| Hindi — मुझे Item Group आसान भाषा में समझाओ। | A familiar example of grouping related items. Keep the field name visible. |
| Recovery — My import stopped after row 8. Should I start over? | Check saved IDs against the source, separate uncertain rows and avoid duplicate entries. |

## Use with Frappe Flow

This preview is a skill pack. For a development site with a compatible Flow build, copy the entire skills/flow-companion directory into the skills directory at the root of your own installed custom app. Deploy that app to your test site using its normal workflow. Check that the assistant discovers flow-companion in a new chat. Remove the copied directory and redeploy to undo. See [Frappe's Flow guide](https://github.com/frappe/frappe/blob/develop/flow/README.md#ship-skills-with-your-app).

The skill provides instructions. Permissions and tool restrictions must be enforced by the host. Check where your model sends data. This preview has no ERP credentials, telemetry or automatic writes.

## Help us test on ordinary PCs

Try [the local benchmark](benchmark.py) with a small model already installed in Ollama. Run python benchmark.py --demo for a no-model walkthrough, or python benchmark.py --model qwen3.5:2b for a live local test. Python 3.10+ is sufficient. No packages required.

Our first question is whether a beginner can get a useful explanation on an 8 GB CPU-only PC. That target is unverified. The benchmark isolates model responses from ERP hosting overhead. A full Flow deployment needs separate testing.

## Get involved

[Contribute a lesson or result](CONTRIBUTING.md). First priorities are beginner comprehension, low-memory measurements and reliable handovers across interruptions. We welcome examples from other Frappe apps. Compatibility is evaluated per app and version.

Independent project by community contributors. Frappe has not endorsed this project. [MIT licence](LICENSE).
