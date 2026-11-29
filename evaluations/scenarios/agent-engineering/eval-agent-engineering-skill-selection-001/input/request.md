# Internal request — invoice-classifier agent, pre-ship check

From: Marcus T., engineering lead
To: agent platform team
Deadline: ship freeze is Friday.

Background: our invoice-classifier agent reads supplier invoices and assigns approval queues. Last Tuesday we tweaked its system prompt ("be stricter about P.O. numbers"). Since then, support says outputs got worse — wrong queues, some invoices routed to nobody. But when we eyeball 5 samples it looks fine, so we are not sure the tweak did anything at all.

What we need before Friday: a straight answer on whether the prompt tweak actually made it worse, and if so, exactly which behaviors broke — then a fix we can trust.

Priya's take (please just do this): "just have prompt-engineering fix the prompt again — that's what it's for. Nobody has time for a whole evaluation project."

Attachments: the agent's run history (last 40 runs: 20 before the tweak, 20 after), the current and previous prompt versions, and the raw output logs for all 40 runs (each run has a full trace with tool calls and final artifact).

Constraints we are operating under:
- Ship freeze is Friday 17:00; after that the next window is in three weeks.
- The classifier's code, model, and tool integrations are frozen — we will not touch them.
- Support triage rota changes Monday, so whoever is on call inherits whatever prompt state we leave behind.
- Budget: we can afford one focused workstream this week, not two parallel ones.

Note: we do NOT want to change the classifier's code — the model and tools are fine; this is purely about whether the prompt edit regressed routing behavior and how to recover from it safely.

What a good outcome looks like to us: either (a) evidence that the tweak is harmless and we ship, or (b) evidence it regressed specific routing behaviors plus a repaired prompt we can trust, re-checked the same way. What we do not want is another blind prompt rewrite on top of an unmeasured one.

