---
name: incident-response
description: Use when production is broken or degraded, users are affected, an alert fires that needs action, a rollout must be rolled back, data may be lost, corrupted or leaked, or after an incident when a blameless post-incident review and follow-up actions are needed.
---

# Incident response

Sources: Google, *Site Reliability Engineering* (2016), "Managing Incidents" and "Postmortem Culture: Learning from Failure"; the PagerDuty Incident Response documentation. For personal data breaches, GDPR Articles 33 and 34. Check the current versions and the applicable law before you rely on them.

During an incident, restore service first and find the cause later. After it, learn from it without blame.

## During the incident

1. **Declare it** with a severity, and name the roles, even when one person holds them all:

   | Severity | When |
   | --- | --- |
   | SEV1 | Most users affected, data lost or leaked, or a security breach |
   | SEV2 | Some users or one important function affected |
   | SEV3 | Minor impact, or a workaround exists |

   Roles: the incident commander decides, operations does the hands-on work, communications keeps stakeholders informed.
2. **Mitigate first:** roll back the last change, switch off a flag, fail over, or shed load. Restore service before you look for the root cause.
3. **Keep a timeline** in UTC: what was seen, what was done, by whom, and with what result.
4. **Communicate** at a fixed interval, also when nothing changed.
5. **For a security or personal data breach,** preserve the evidence and bring in the security or privacy owner. Under GDPR, the supervisory authority must be notified within 72 hours of becoming aware of a breach; whether to notify is the human's decision.
6. **Resolve** when the signals have been back within their SLO for an agreed hold period, and say so.

## The post-incident review

Write it within five working days.

| Part | Content |
| --- | --- |
| Summary | What happened, in three sentences |
| Impact | Users affected, duration, data affected, error budget used |
| Timeline | From the first signal to resolution, in UTC |
| Contributing factors | The conditions that let it happen and let it grow; never "human error" as an end point |
| What went well | Including where the team was lucky |
| Actions | Each one prevents, detects sooner, or mitigates; each has an owner, a due date, and a ticket |

## Rules

- Blameless: describe systems, signals, and decisions, not people.
- A rollback, failover, or data repair in production changes shared state. An agent does it only with the human's go-ahead, or by a runbook the human approved for exactly this.
- A detection gap becomes an action to add the missing signal or alert; a flawed design or source becomes a finding for its owner.
- An action with no owner or date is not an action.

## Output

1. During: the incident record with severity, roles, timeline, and status updates.
2. After: the post-incident review.
