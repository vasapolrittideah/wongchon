# Spec: rules for adding and changing tests

Draft for [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189). A person settles the points under To confirm one at a time. The requirements and the design follow when all of them are settled.

## To confirm

1. **A criterion that no automated test can check: who decides that it gets no test, and what takes its place?**
   - **Evidence:** no source that we found says where "cannot be tested" ends and "hard to test" begins. The [`tdd` skill of pstack](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/skills/tdd/SKILL.md) lets the agent skip a test that would be impractical, use the closest other check and say why. The [`test-driven-development` skill of superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) rejects testing by hand as an excuse, and asks a person for each exception. The [`finalize` steps of BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/finalize.md) mark what was not run as not verified.
   - **If the choice is wrong:** with too much freedom, "cannot be tested" becomes an excuse, and the behaviour can break later without anyone seeing it. With too little, work stops for questions with an obvious answer.
   - **Proposal:** the agent decides alone when a test cannot give a clear result at all: a person has to judge it, it depends on an outside system that a test cannot reach, or it shows only after the merge. It tests the part that can be tested, checks the rest as `conventions/evidence.md` says, and names the criterion and the reason under Verification. A test that is only hard, slow or expensive to write is no such case. The agent writes it, or asks a person first.
2. **What counts as weakening a test.** Research is under way.
3. **What an agent shows before it changes a test that is itself wrong, and who decides.** Research is under way.
4. **What the reviewing agent compares, and how the link between a criterion and its test is shown.**
5. **Where the rules are written.**
