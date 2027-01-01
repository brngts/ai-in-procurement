# Supplier onboarding agent (n8n demo)

The demo from the talk. Someone asks in chat "can we add Acme as a supplier?",
and the agent:

1. collects what's missing (it asks, it never guesses),
2. calls the **Check supplier** workflow: live EU VAT check, duplicate check,
   risk tier, documents, approver and quotes, all in plain code,
3. explains the result and asks "Shall I create it?",
4. calls **Create supplier** only after a person presses **Approve**.

**The agent decides what. The workflow decides how. You decide whether.**

All suppliers are made up. The only outside service is the public EU VIES VAT
check, which needs no account.

## What's here

| File | What it is |
|---|---|
| `workflows/check-supplier.json` | Sub-workflow, read-only. Import into n8n. |
| `workflows/create-supplier.json` | Sub-workflow, writes data. Import into n8n. |
| `workflows/reset-demo-data.json` | Run by hand: fills the supplier table with 5 made-up suppliers and empties the checklist. |
| `supplier-onboarding-skill.md` | The skill: the judgment (which facts, when to ask, when to stop). |
| `agent-instructions.md` | The agent's instructions and the two tool definitions. |

The workflows come without IDs or credentials. After import you pick your own
data tables and workflows in a few nodes (each workflow has a note that says
which).

## Build it (about 30 minutes)

You need an n8n account (n8n Cloud or self-hosted, a recent version with
**Data tables**) and an API key for an AI model, for example Anthropic or
OpenAI.

### 1. Create two data tables

In n8n, open **Data tables** and create:

**Demo - Suppliers**

| Column | Type |
|---|---|
| supplier_id | String |
| legal_name | String |
| country | String |
| vat_id | String |
| category | String |
| annual_spend_eur | Number |
| personal_data | Boolean |
| risk_tier | String |
| status | String |
| requested_by | String |
| contact_email | String |

**Demo - Onboarding checklist**

| Column | Type |
|---|---|
| supplier_id | String |
| legal_name | String |
| document | String |
| owner | String |
| status | String |

### 2. Import the three workflows

For each JSON file: create a new workflow, then use **Import from file** in the
workflow menu (or paste the file's content onto the empty canvas). Then:

1. **Demo - Reset demo data:** pick your two tables in the four data table
   nodes. Run it once. The supplier table now has 5 made-up suppliers.
2. **Demo - Check supplier:** in *Get existing suppliers*, pick **Demo - Suppliers**.
3. **Demo - Create supplier:** in *Run Check supplier again*, pick **Demo - Check
   supplier**. In the three data table nodes, pick your two tables.
4. Save and publish (activate) **Check supplier** and **Create supplier**, so the
   agent can call them.

### 3. Build the agent

n8n has two ways to build an agent. Use whichever your n8n shows.

**n8n Agents (newer n8n):**

1. Create a new agent. Choose a model and add your model credential.
2. Paste the instructions from `agent-instructions.md`.
3. Add a skill named `supplier-onboarding` with the text of
   `supplier-onboarding-skill.md` (everything after the second `---`) and the
   description from its top.
4. Add two workflow tools, `check_supplier` and `create_supplier`, with the
   descriptions in `agent-instructions.md`. Turn on **require approval** for
   `create_supplier`.
5. Turn on memory so it remembers the conversation.

**AI Agent node (any recent n8n):**

1. New workflow: **Chat Trigger** → **AI Agent** with a chat model and
   **Simple Memory**.
2. System message: the instructions from `agent-instructions.md`, followed by
   the full skill text.
3. Add two **Call n8n Workflow** tools pointing at the two sub-workflows, with
   the names and descriptions from `agent-instructions.md`.
4. Put a human approval in front of `create_supplier` (n8n supports human
   review on tool calls), or leave it out and only test the check.

### 4. Try it

Run **Demo - Reset demo data** first, then chat:

1. **A clean supplier.**
   "Hi! Can we add Google Ireland Limited as a supplier? VAT IE6388047V,
   Ireland. It's for cloud hosting, about 40k a year. They won't see any of our
   data. Contact is vendors@example.com."
   Expect: **Ready to onboard**, VAT valid in VIES, Tier 2, head of department
   approves, 3 quotes. Say "Yes please" and approve: you get SUP-1006, the
   checklist and a welcome email draft (not sent).
2. **A duplicate.**
   "Please onboard Bluebird Cloud Analytics, VAT IE0000002X, Ireland.
   Analytics software, 20k a year, they'll process our customer data.
   billing@bluebird.example"
   Expect: **Stop: this supplier already exists** (SUP-1002). Nothing created.
3. **A messy request.** "hey can you set up Acme for us? asap"
   Expect: it asks for the missing facts instead of guessing.

The clean example uses a real, public VAT number because VIES only confirms
registered numbers. Use any real EU company you like. If VIES is down, the
check says so, marks the VAT as **not verified** and adds a re-check to the
checklist. That's a good example of why exact steps belong in a workflow, not
in a prompt.

### 5. Connect chat (optional)

Connect the agent to Slack or Microsoft Teams from n8n so people can ask it
where they already work.

## The rules it uses

Same numbers as the example context repo (`procurement-context/policies/`):

- **Tier 3:** personal or customer data, or above EUR 100k a year. Adds DPA
  checked by Legal and CFO sign-off.
- **Tier 2:** internal company data, or EUR 25k to 100k. Adds NDA and security
  review (Head of IT).
- **Tier 1:** everything else. Supplier form and bank details.
- **Approver by spend:** up to 10k budget owner, 10k to 50k head of
  department, above 50k CFO. Three quotes above 25k.

Change them in the *Apply fixed rules* node of **Check supplier**. That's the
point: the rules live in one place, in code, and the agent only explains them.
