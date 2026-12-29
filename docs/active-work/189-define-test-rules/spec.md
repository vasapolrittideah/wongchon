# Spec: rules for adding and changing tests

Draft for [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189). A person settles the points under To confirm one at a time. The requirements and the design follow when all of them are settled.

## To confirm

1. **A criterion that no automated test can check: who decides that it gets no test, and what takes its place?**
   - **Evidence:** no source that we found says where "cannot be tested" ends and "hard to test" begins. The [`tdd` skill of pstack](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/skills/tdd/SKILL.md) lets the agent skip a test that would be impractical, use the closest other check and say why. The [`test-driven-development` skill of superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) rejects testing by hand as an excuse, and asks a person for each exception. The [`finalize` steps of BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/finalize.md) mark what was not run as not verified.
   - **If the choice is wrong:** with too much freedom, "cannot be tested" becomes an excuse, and the behaviour can break later without anyone seeing it. With too little, work stops for questions with an obvious answer.
   - **Proposal:** the agent decides alone when a test cannot give a clear result at all: a person has to judge it, it depends on an outside system that a test cannot reach, or it shows only after the merge. It tests the part that can be tested, checks the rest as `conventions/evidence.md` says, and names the criterion and the reason under Verification. A test that is only hard, slow or expensive to write is no such case. The agent writes it, or asks a person first.
2. **What counts as weakening a test?**
   - **Evidence:** published rules name single forms, such as a skip or a removed assertion, and none names a longer time limit, more retries or changed test data. agent-skills uses one idea for tests, linters and thresholds: a tighter bar can be silent, a looser one must be visible. pstack judges a test by whether it still fails when the behaviour breaks. See [agents/weakened-and-wrong-tests.md](../../research/agents/weakened-and-wrong-tests.md).
   - **If the choice is wrong:** a list alone misses forms that nobody thought of, and calls a renamed test weakened. A principle alone leaves room for excuses.
   - **Proposal:** a principle with examples of both sides. A change weakens a test if, afterwards, the test can miss a fault that it would have caught before, although the wanted behaviour is the same. The size of the change does not matter. Issue #190 can use the same sentence for other checks.
3. **What does an agent show before it changes a test that is itself wrong, and who decides?**
   - **Evidence:** in a study of single assertions, a model called about a third of the correct ones wrong when the code was faulty, and fewer than a tenth when it was right. The most detailed published procedure asks for evidence from outside the code, and for a sign that the corrected check can still fail. It covers formal checks, not tests. See the same research file.
   - **If the choice is wrong:** an agent "corrects" a test that had found a real fault. Or work stops for a question about a clear mistake.
   - **Proposal:** the agent corrects the test by itself only if a source other than the code and the test says what is right, such as the criterion or the official documentation. The correction gets a commit of its own and is named in the pull request. Without such a source, a person decides.
4. **What the reviewing agent compares, and how the link between a criterion and its test is shown.**
5. **Where the rules are written.**
