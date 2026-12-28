# Plan for issue #128

The maintainer accepted option C of [spec.md](spec.md) on 2026-12-28. This file is deleted before the pull request is ready for review.

1. Write `docs/decisions/0003-….md` in the form of ADR-0002: the choice, the options, the reasons and the conflicts with our rules.
2. Update the research. It says only what the sources say, and the comparison with our rules goes in ADR-0003:
   - `agents/agent-skills-and-similar-tools.md`: all 26 skills, and the corrections that the spec names
   - `agents/claude-code-plugin-dependencies-and-updates.md`: fixing a version, turning off skills, cost in context
   - `agents/quality-bar.md`: which files the sample check finds, and the parts worth reusing
3. Update `ROADMAP.md`: Step 2.3 in progress, its settled notes removed, and the ideas for later steps added. Correct the sentence in ADR-0002 that calls this choice open.
4. Delete `docs/changes/128-agent-skills-decision/`.

Proof: `mise run check` passes, every quoted line is checked against commit `702dac3` of agent-skills or the page of the documentation, and each acceptance criterion in the issue is checked by hand. No test plugin is installed, because the issue asks for one only if Wongchon depends on agent-skills.
