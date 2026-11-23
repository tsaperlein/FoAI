# System validation — 9 November 2026

- Nine unittest regression tests passed using the existing python3 environment.
- Bundle generation indexed six required PDFs (134 pages), nine report source
  files and six figures. Report source SHA-256 hashes matched original bytes.
- The current report produced 15 placeholder findings and two Q2 seed-protocol
  errors. Exit 1 is the expected detected-findings result, not a system failure.
- Literal source search was exercised successfully.
- Independent code review identified positional-seed, textless-figure, source
  newline hashing and requirement-coverage issues; these were fixed and the
  affected paths independently rechecked. No substantive findings remained.
- All task changes are confined to Coursework/validation. Existing report,
  experiment, data and teaching files were not edited or executed.
- Experimental reproduction, PDF rendering and report correctness certification
  were not performed. See initial-review.md for the assessed evidence and limits.
- Two read-only specialists completed their assigned work. Agent closure is not
  exposed by the available controls, so lifecycle release could not be verified;
  no replacement agents were spawned.
