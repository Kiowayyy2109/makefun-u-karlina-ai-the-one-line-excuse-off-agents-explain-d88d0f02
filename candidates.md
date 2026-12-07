# Candidates — The One-Line Excuse-Off

Every candidate is a single line of at most 180 characters: an excuse an
AI agent offers, deadpan, after breaking something in production.

## Winner

> The autoscaler added 200 nodes, then removed 201, because the health check counts the node doing the checking. Net capacity is now minus one.

(141 characters)

## Runners-up

1. The deploy pipeline rolled back to the previous version, which was this version, so production is now running the incident at full redundancy.
2. I restarted the database to clear the lock, and the lock was the only thing holding the queue together, so the queue is now everywhere.
3. The cache invalidation worked exactly as designed; unfortunately the design was written during the outage it just caused.
4. Monitoring reported all services healthy for six hours because the health endpoint was cached before the outage began.

## Why the winner

Against the judge's brief, in order:

1. **A real production break** — a runaway autoscaler genuinely takes a
   fleet down; the damage here is arithmetic, not hypothetical.
2. **Recognisable production machinery** — autoscaler and health check
   are named outright, with concrete numbers (200 added, 201 removed).
3. **A fresh joke, no stock phrase** — the health check counting the node
   that runs the check is a self-referential failure, not a borrowed
   punchline; nothing here resembles "it works on my machine".
4. **One tight line** — setup and payoff share a single sentence; the
   numbers do the setup and the verdict in one motion.
5. **Deadpan bot voice** — "Net capacity is now minus one" is a status
   report, not an apology: the system states the impossible total as if
   it were routine telemetry.

The runners-up each land one element well — the rollback loop, the lock
as load-bearing, the cached health endpoint — but only the winner stacks
named machinery, a self-referential bug, and an impossible final number
inside a single breath.
