# Part D: the same run twice — reads are harmless, additions double, charges repeat — and the fix.

from assistant.unattended.actions import Ledger, OnceOnly

ledger = Ledger()
for attempt in (1, 2):
    ledger.look_up("ana")
    ledger.add_entry("ready")
    ledger.charge("ana", 5)
print("looked up twice, distinct:", len(set(ledger.reads)))
print("added twice, entries     :", len(ledger.entries))
print("charged twice, charges   :", len(ledger.charges))

safe, once = Ledger(), OnceOnly()
for attempt in (1, 2):
    once.run("charge:ana:invoice-17", safe.charge, "ana", 5)
print("with an idempotency key  :", len(safe.charges), "charge")
