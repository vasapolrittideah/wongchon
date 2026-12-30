# Production signals and alerts

Which signals from production others act on at once, later or not at all, who notices a problem first, whether a runbook for each alert helps, how tools recognise a problem that they already know, how one person hears of an urgent one, what a record of a problem holds, and where a small script that watches can run. Tools that collect errors are compared in [tooling/error-monitoring.md](error-monitoring.md).

## What the sources say

**Which signals count**

- Google's reliability engineers know three results: act now, act within days, or only a log. They alert on what users notice, and on a cause only if it is certain and about to do harm. Prometheus advises the same.
- PagerDuty treats an app that is down for most users, or data that was exposed, as a major incident. A failed scheduled job outside its main service is of low urgency, and a bug that does not stop anyone only gets a ticket.
- Prometheus advises a call for a person when a scheduled job has not succeeded for at least two full runs, so that one failed run needs nobody.
- With few users, a rate says little. In Google's example, one failure among 10 requests in an hour is already 10%. Google accepts looking at every single failure if each request matters. Artificial requests help, but can hide real failures.
- Google opens a bug for every report, also for one that came by email or chat.

**Who notices first**

- In 152 severe incidents of Microsoft Teams, monitoring noticed about 55%, users outside 29%, partner teams 10%, and the team itself 6% (section 4.2.1).
- In 306 services of Microsoft in 2022, monitoring noticed 96.7% of all incidents (section 2, on Figure 1c). The two numbers cover different incidents and cannot be compared.

**Runbooks**

- Google's book says that written instructions make repairs about three times as fast, without data or a method.
- In a study of Microsoft, incidents of the two most severe levels with a linked guide took about 13 hours on average until the harm was ended, and those without about 19 (section 2.1). For severity 1, the text gives the opposite, about 36 hours with a guide and 2 without, although its sentence says that a guide helped. Known problems may simply have a guide more often.
- Google says that details go out of date as fast as production changes. In 428 comments on guides at Microsoft, 32% were about something missing, 13% about a broken link, 11% about a mistake and 6.5% about something out of date (section 2.2). These are shares of the comments, not of the guides.
- The skill `observability-and-instrumentation` in agent-skills asks for at least three lines for each alert: what it means, what to check first, and whom to tell. They are kept in `docs/runbooks/`. It wants every alert to need an action, and to be tested once. It names no source.
- AWS wants a defined process with an owner for each alert.

**A problem that is already known**

- Sentry groups errors by a fingerprint that the project sets, then by the stack trace in the project's own code, then by the kind of error and its text. It calls the text much less reliable. GlitchTip uses the title, the place in the code and the kind of event.
- **When a solved problem comes back,** Sentry, GlitchTip and Rollbar open the same entry again. AWS, GitLab and the GitHub receiver of Alertmanager make a new one.
- The GitHub receiver of Alertmanager and the action `create-an-issue` look for an open issue with exactly the same title.
- GitHub's search finds text in a hidden comment, but quotes do not make it exact, and it can return an incomplete result. We found no promise about how soon a new issue shows up.
- Against a flood, Alertmanager groups alerts, mutes those that a larger one explains, and can wait until a problem has lasted for some time. Rollbar can tell a person again at the 10th, 100th and 1,000th time.

**Urgent problems and one person**

- An old post by GitHub says that it sends no email about a person's own activity unless a setting is turned on. The present documentation still names that setting, but not its default. So an issue that a script opens with the account of the person may tell nobody.
- GitHub's mobile app sends a push only for some events, such as a mention or an assignment, and a new issue is not one of them.
- If a scheduled workflow fails, GitHub tells the person who made it or last changed its schedule.
- ntfy sends a push to a phone. Healthchecks.io tells a person when an expected sign of life does not come, and is free for 20 jobs.
- AWS calls a problem urgent if its harm grows quickly. GitLab names a service that is down, lost data and a confirmed attack.
- Google advises stopping the harm before looking for the cause, and keeping the evidence.

**What a record holds**

- Google asks for what was expected, what happened, and how to repeat it.
- Sentry shows when a problem was first and last seen, in which version, how often, and for how many users.
- GitLab's template has the effect on customers, the present state, the start and the end, and a cause that is still open.
- Google says that in production often only a probable cause can be found. We found no source that keeps a guess and a proven cause in separate fields.

**Where a script can run**

| Place | Limits |
|---|---|
| A schedule in GitHub Actions | At most every five minutes. It can be late or left out, and stops in a public repository after 60 days without activity. In a public repository, everyone who is signed in can read the output |
| UptimeRobot, free | 50 checks, every five minutes |
| Cron on the server itself | Stops together with the server, so something outside has to notice that |
| A cloud scheduled task of Claude Code | At most once an hour, and each run uses a model |

Prometheus advises watching the monitoring too, best with one test from outside.

## Limits of the evidence

- Nearly all of this is advice from large companies with people on call. We found nothing that was measured for one person or a service with few users.
- The studies cover Microsoft, and their results on runbooks are correlations.
- We tested only GitHub's search. We did not test whether an issue from a person's own account tells that person, or any tool.
- Prices and limits were read on 2026-12-30 and can change.
- Whether GitHub's terms allow monitoring on its machines is not clear to us. They exclude activity that has nothing to do with producing, testing or deploying the project.

## Sources

Read on 2026-12-30 by two research subagents, who read the long pages by searching their text. We then compared these statements with the text of their pages: Google on few requests, on stopping the harm first and on runbooks, Prometheus on scheduled jobs, PagerDuty on failed jobs, the study of guides for incidents, the runbook of agent-skills, how Sentry groups errors, what Sentry, GlitchTip, Rollbar, AWS, GitLab and the GitHub receiver do with a problem that comes back, GitHub on email about a person's own activity and on schedules, and the free plans of Healthchecks.io and UptimeRobot. We did the same with the two studies on who notices first. Only a subagent read the others.

- Google: [introduction](https://sre.google/sre-book/introduction/), [monitoring](https://sre.google/sre-book/monitoring-distributed-systems/), [finding causes](https://sre.google/sre-book/effective-troubleshooting/), [alerts and few requests](https://sre.google/workbook/alerting-on-slos/), [on-call](https://sre.google/workbook/on-call/) and [responding to incidents](https://sre.google/workbook/incident-response/)
- Prometheus: [alerting](https://prometheus.io/docs/practices/alerting/), [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/) and its [GitHub receiver](https://github.com/m-lab/alertmanager-github-receiver)
- PagerDuty: [severity](https://docs.pagerduty.com/ops-guides/incident-response-guide/severity-levels) and [alerting](https://docs.pagerduty.com/ops-guides/incident-response-guide/alerting-principles)
- AWS: [a process for each alert](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_event_response_process_per_alert.html), [what comes first](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_event_response_prioritize_events.html) and [repeated entries](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-working-deduplication.html)
- GitLab: [incidents](https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/incident-management/), [template](https://gitlab.com/gitlab-com/gl-infra/production/-/raw/master/.gitlab/issue_templates/incident.md) and [alerts](https://docs.gitlab.com/operations/incident_management/integrations/)
- Sentry: [grouping](https://docs.sentry.io/concepts/data-management/event-grouping/), [states](https://docs.sentry.io/product/issues/states-triage/) and [details](https://docs.sentry.io/product/issues/issue-details/). GlitchTip: [grouping](https://gitlab.com/glitchtip/glitchtip-backend/-/raw/master/apps/event_ingest/utils.py) and [states](https://gitlab.com/glitchtip/glitchtip-backend/-/raw/master/apps/event_ingest/process_event.py). Rollbar: [notifications](https://docs.rollbar.com/docs/notifications)
- GitHub: [search](https://docs.github.com/en/rest/search/search), [email about a person's own activity](https://github.blog/news-insights/the-library/email-updates-about-your-own-activity/), [notifications](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications), [failed workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/notifications-for-workflow-runs), [schedules](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features) and the action [create-an-issue](https://github.com/JasonEtco/create-an-issue)
- Other tools: [Healthchecks.io](https://healthchecks.io/docs/), [ntfy](https://docs.ntfy.sh/publish/), [UptimeRobot](https://uptimerobot.com/pricing/) and [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/observability-and-instrumentation/SKILL.md), read at commit `50f1dbc`
- Research: [incidents of Microsoft Teams](https://www.microsoft.com/en-us/research/wp-content/uploads/2022/09/3542929.3563482.pdf), [gaps in monitoring](https://jonathanmace.github.io/papers/ganatra2023detection.pdf) and [guides for incidents](https://ar5iv.labs.arxiv.org/html/2205.13457)

## Used by

- The rules on signals, known problems, urgent problems and the runbook in [conventions/production-problems.md](../../../conventions/production-problems.md)
- The notes for Step 6.2 and Phase 8 in [ROADMAP.md](../../../ROADMAP.md)
