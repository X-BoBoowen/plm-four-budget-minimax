# Independence Rules

Status: `FROZEN BEFORE SCIENTIFIC EVALUATION`.

## Permitted primary inputs before four-report freeze

- Candidate-C0 PDF, TeX, scientific sections, appendices, figures, tables,
  macros, and bibliography;
- primary works actually cited by the paper;
- primary full texts used for the mandated collision check;
- official ICLR 2027 reviewer, AC, AI, author, and scoring-form guidance.

Candidate-C0 administrative QA files may be hashed as manifest members but
must not be used as scientific evidence.

## Forbidden inputs before four-report freeze

- every earlier project mock-review report;
- Master-R1 Reviewer reports;
- every earlier Area-Chair synthesis;
- author-side claim ledgers, self-evaluation verdicts, ranking records, and
  prior internal accept/reject recommendations;
- any report produced earlier in this same four-review sequence.

## Technical limitation and procedural mitigation

The executor is a single persistent model context and cannot claim literal
memory erasure.  Independence therefore means procedural source isolation:
forbidden files are not opened in this phase; their contents are not quoted or
used; an access log records permitted reads; each report is finalized and
hashed before the next begins; later reports use only manuscript/primary-source
evidence and do not refer to earlier judgments.  This is the strongest
available non-fabricated independence guarantee.

## Leakage response

If a forbidden file is opened before the four-report freeze, record the exact
file and time.  The affected review is marked non-independent and cannot count
toward Terminal A unless PI separately authorizes a replacement review.
