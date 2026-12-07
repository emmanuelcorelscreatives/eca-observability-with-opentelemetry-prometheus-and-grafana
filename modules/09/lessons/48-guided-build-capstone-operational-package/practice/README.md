# Capstone submission starter (lessons 48–49)

[The submission template](submission-template/START-HERE.md) supplies the nine
package files described in lesson48 and the separate independent review record
from lesson49 (ten files total). It contains **no completed evidence**. Copy `submission-template`
to `submission` at the root of **your own existing instrumented application
repository**. Do not replace your application with this documentation repository;
do not fabricate a Compose stack or change its saved request method to GET.
Keep the real app/configuration in place and point the guide to them.

Fill every `[FILL]` field from your actual authorized lab and remove the unfilled
template banner only when appropriate. The file-existence check in the original
command card cannot establish evidence completeness or application correctness.

With Python3, from this directory:

```sh
python3 check_package.py --draft submission-template
python3 check_package.py /path/to/your/project/submission
```

The first command checks draft paths and deliberately prints NOT READY. The
second fails until template markers are removed; the supplied blank template
must fail strict mode. A missing file, empty required file, broken relative
Markdown path or outside-package path fails both modes. The checker is offline;
it does not run commands, load-test a service, grant permissions, inspect secret
contents or verify an independent person's observations. A pass is **not** a
course acceptance decision. Removing markers without doing the work proves
nothing; the lesson's self-review/rubric remains authoritative.

## Work sequence

1. Name the tested application revision plus any actual local changes. Record
   setup, primary and negative inputs/expected/observed outcomes separately.
2. Retain failures and uncertain trace matches; write a supported diagnosis and
   limits. Correct the actual defect, then perform fresh checks with new times.
3. Verify guide links, ownership, safe recovery instructions and the permitted
   evidence references. Remove secrets and unnecessary customer data manually.
4. Give the corrected revision to an independent reviewer starting from written
   instructions, without a spoken walkthrough. Lesson49's restricted-dashboard
   case has its own access branch in HANDOVER and separate pending retests in
   REVIEW. Do not claim a hypothetical review happened.
5. Assess each required condition independently. A score above70 cannot replace
   an unresolved live check, safe access route or integrity requirement.

No dashboards, permissions, application code, live stack, evidence, reviewers or
successful results are manufactured by these templates.
