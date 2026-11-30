# Research protocol: Application Security Playbooks

Status: planned reproducibility work; AI-assisted protocol, not historical evidence or a completed experiment.

## Research question
Can a repeatable security review checklist produce actionable and traceable remediation tasks?

## Method and scope
Apply a checklist to a fictional service, map each check to evidence and assign remediation and retest criteria.
Only owned or explicitly authorized environments. Default to offline fixtures; never use production credentials or third-party private data.

## Required evidence
Review checklist, control mapping, exception log and retest record.
Record tool versions, date, environment, expected and actual results, limitations and independent retest status. Keep confidential evidence outside the public repository.

## Acceptance criteria
- Positive and negative controls are documented.
- A second run reproduces the result.
- Remediation has a corresponding regression test.
- Unverified hypotheses are labeled as such; no CVE, bounty or impact claim without evidence and authorization.

## Reference to consult
OWASP ASVS. Reference listed for further reading, not a claim of completed review.

## Publication checklist
- [ ] Recover original material and confirm rights to publish.
- [ ] Implement or recover a synthetic lab.
- [ ] Execute and record tests.
- [ ] Review secrets, identifiers and disclosure permissions.
- [ ] Publish reviewed results and limitations.
