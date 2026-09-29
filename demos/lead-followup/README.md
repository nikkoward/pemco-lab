# Lead Follow-up Queue Demo

A deliberately small demo of a revenue-adjacent automation: turn an existing lead list into a prioritized follow-up queue.

It does **not** send messages and does not require customer credentials. The point is to make the decision layer auditable before adding WhatsApp, email, CRM or AI integrations.

## Run

```bash
python3 lead_followup_queue.py sample_leads.csv --today 2026-09-29
```

## Why this shape

Small businesses often lose value because follow-up is inconsistent. A useful automation should make three things visible:

1. who needs attention;
2. why they are prioritized;
3. what the next bounded action is.

The messaging layer can be added later, after the queue logic and ownership rules are accepted.
