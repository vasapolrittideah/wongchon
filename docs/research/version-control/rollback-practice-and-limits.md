# Rollback practice and its limits

How often others practise rolling production back and what shows that it worked, how often a rollback solves an incident, what it cannot undo, when others fix forward instead, which changes get a written plan for a rollback, and where the procedure is written down. What the rollback of a certain host, registry or GitHub does is in [another file](rollbacks-on-hosts-registries-and-github.md).

## What the sources say

**How often it is practised**

| Source | How often | Where |
|---|---|---|
| Google's reliability engineers, 2017 | On purpose, if there was none for a few weeks, while the new version is healthy. Then forward again | Production, with many servers behind a load balancer |
| GitLab | Two dates in the template for each monthly release. Both are optional, and fall away for someone who is skilled or has just done a rollback | Staging |
| Amazon, 2019 | No calendar. In general, a test of going up and down again before a change goes out | A test environment like production |
| Kubernetes | Once for each feature, before it reaches beta: up, down and up again. A test by hand is enough | A test cluster |
| AWS Well-Architected | The plan is tested before the change goes to production. The team chooses how often it holds larger exercises | Not production at first |
| Azure Well-Architected | No interval | Outside production first, then in it |

**What shows that it worked**

- GitLab records the version before and after, the link to the pipeline and the output of the commands. The pipeline has to include its tests.
- Amazon puts the new version on half of the servers, then on all, and then goes back. Each stage lasts until every kind of request and job has run once.

**What has been measured**

- In 152 severe incidents of Microsoft Teams, a rollback was the most common way to end the effect, with 22.4%. A change of the infrastructure came next, with 21.1% (Figure 2). The study uses the word widely: 35% of these rollbacks reverted code, 24% reverted a setting by hand, and 41% went back to an older build (section 3, "Rollback"). So about 9% of all the incidents ended with an older build, by our own calculation. Correcting code or settings by hand took significantly longer than a rollback (Finding 6). About 35% of the recent severe incidents were left out, because they had no complete report (the text before section 3).
- In a study of severe incidents of Microsoft's cloud services for generative AI, a rollback was only the third most common way. It ended 15.2%, of which 8.9 points were code or a library and 6.3 points were settings (section VII-B). Improvised fixes ended 22.4% (section VII-E), and 19.7% ended by themselves (section VII-G). In Microsoft's other cloud services, a rollback ended only 5.8%, improvised fixes ended 54.7%, and 22.9% ended by themselves (Figure 8). In both groups, a rollback was among the ways that took the least time on average (Figure 9, read from the height of the bars). This does not show that it would have been as fast for the other incidents.
- Between 2010 and 2017, new versions of programs set off 37% of Google's outages, and changes of settings 31% (Table C-1).
- In an exercise at Google, the steps for going back had faults, because they had not been tested in a test environment. This made the outage longer (chapter "Emergency Response"). This is one case.

**What a rollback does not undo**

- **Data in a new form:** Amazon calls this its most common reason why a rollback is not possible. It uses two deployments: first every server learns to read the new form, and only later do servers write it. A study of 123 failed upgrades in distributed systems traces about two thirds to versions that did not fit together (Finding 5), and 60% of those to stored data (section 4.1).
- **The structure of a database:** Google and DORA advise adding the new structure beside the old one, so that the program can go back without the database. This is called parallel change, or expand and contract. Data that exists only in the new structure is still lost after the switch.
- **Down migrations,** which undo a migration, bring the structure back, but not data that the migration changed. The documentation of Prisma says so. That of Flyway warns about migrations that delete something, says that undoing does not help after one that stopped halfway, and suggests that the database stays compatible with the older program. Atlas, which sells another way, advises against writing them in advance, because undoing an added column deletes what it holds.
- **A step that deletes data:** GitLab runs these separately and later. After them, it does not go back to an earlier version, and a command checks this first.
- **Actions that are done:** a payment is refunded, not taken back. Microsoft describes an action that makes up for the first one, which can fail too and must be safe to repeat.
- **Installed programs:** Google says that a mobile app cannot be rolled back, and advises a new version and a switch that turns the feature off.
- **A fixed vulnerability:** going back can bring it back. Google suggests a list of versions that may not run again.

**When others fix forward**

- Google prefers to go back first and to look for the cause afterwards, because fixes made in a hurry often fail or make things worse. After damaged data, going back alone is not enough.
- AWS asks for a rule that says when a fix forward is allowed, but names no cases.
- The cases that we found are installed programs and data that has passed the point of no return. GitLab also advises against a rollback for small incidents, because it takes many other changes away too.

**Which changes get a written plan**

- AWS asks for one for changes in general.
- GitLab asks for one if a change has some risk, has steps by hand, stops deployments or affects several departments. It asks for none if a merge deploys by itself and a revert of it is the rollback.
- Azure treats everything that is deleted as impossible to undo, and asks for a backup first.
- The plans of GitLab, Google and Kubernetes hold, between them, what sets the rollback off, the steps with their expected time, who decides, who does it, how to see that it worked, and what happens to the data. No single one has all of these.

**Where the procedure is written**

- AWS advises one central place, such as a repository, a named owner, and a trial by someone who did not write it.
- Google advises using the same system for urgent and for ordinary releases, so that it is used all the time. It warns that instructions go out of date as quickly as production changes.
- Google's book on reliability says that written instructions make repairs about three times as fast as improvising (chapter "Introduction", in the paragraph on the "playbook"). It gives no data or method for this.

## Limits of the evidence

- Every frequency is advice without a measurement. We found no study on how often a rollback fails, on whether practising it shortens an outage, or on written instructions with a control group.
- Google, Amazon, GitLab and Microsoft describe their own work, which is far larger than that of one person. A shared staging system or several servers cannot be assumed in a small project.
- The studies of incidents show how often a rollback was used, not that it would have helped in the others.
- Two pages of AWS say that they are historical and will be replaced. We did not find the new ones.
- We found no good source on going back past a changed secret, or on messages that were already sent.

## Sources

Read on 2026-12-30 by a research subagent. The PDFs were read as extracted text, so their figures were not checked, except Figures 8 and 9 of the study on generative AI, which we looked at as pictures. We then compared the statements of Google on practising and on going back first, of GitLab on practising, of Amazon, Prisma and Flyway, and every number under "What has been measured" with the text of their sources, and also the numbers on failed upgrades and on written instructions.

- Google: [releases and rollbacks](https://cloud.google.com/blog/products/gcp/reliable-releases-and-rollbacks-cre-life-lessons), [emergency response](https://sre.google/sre-book/emergency-response/), [introduction to the book](https://sre.google/sre-book/introduction/), [on-call](https://sre.google/workbook/on-call/), [what set off outages](https://sre.google/workbook/postmortem-analysis/), [plan for a launch](https://sre.google/static/pdf/CreatingProductionLaunchPlan.pdf), [mobile apps](https://static.googleusercontent.com/media/sre.google/en//static/pdf/EngineeringReliableMobileApplications.pdf) and [recovery in secure systems](https://google.github.io/building-secure-and-reliable-systems/raw/ch09.html)
- GitLab: [template for a monthly release](https://gitlab.com/gitlab-org/release-tools/-/raw/master/templates/monthly.md.erb), [practising a rollback](https://gitlab.com/gitlab-org/release/docs/-/raw/master/runbooks/recurring-rollback-practice.md), [doing one](https://gitlab.com/gitlab-org/release/docs/-/raw/master/runbooks/rollback-a-deployment.md), [which changes need a plan](https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/change-management/) and [the template for it](https://gitlab.com/gitlab-com/gl-infra/production/-/raw/master/.gitlab/issue_templates/change_management.md)
- Amazon and AWS: [safe rollbacks](https://builder.aws.com/content/3F04j2yRAAMBuPSPs50xwXZqg01/ensuring-rollback-safety-during-deployments), [plans for failed changes](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_mit_deploy_risks_plan_for_unsucessful_changes.html), [exercises](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_testing_resiliency_game_days_resiliency.html) and [written procedures](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_ready_to_support_use_runbooks.html)
- Microsoft: [disaster recovery](https://learn.microsoft.com/en-us/azure/well-architected/reliability/disaster-recovery), [safe deployments](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments) and [actions that make up for others](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction)
- Kubernetes: [template for a new feature](https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/NNNN-kep-template/README.md)
- Databases: [DORA](https://dora.dev/capabilities/database-change-management/), [parallel change](https://martinfowler.com/bliki/ParallelChange.html), Prisma on [expand and contract](https://www.prisma.io/dataguide/types/relational/expand-and-contract-pattern) and [down migrations](https://www.prisma.io/docs/orm/v7/prisma-migrate/workflows/generating-down-migrations), [Flyway](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/undo-migrations) and [Atlas](https://atlasgo.io/blog/2024/04/01/migrate-down)
- Payments: [refunds at Stripe](https://docs.stripe.com/refunds)
- Research: [incidents of Microsoft Teams](https://www.microsoft.com/en-us/research/wp-content/uploads/2022/09/3542929.3563482.pdf), [incidents of services for generative AI](https://arxiv.org/html/2504.08865v2) and [failed upgrades](https://www.cs.purdue.edu/homes/yonglezh/pub/upgrade-sosp21.pdf)

## Used by

- The rules for rollbacks in [conventions/rollbacks.md](../../../conventions/rollbacks.md)
- Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
