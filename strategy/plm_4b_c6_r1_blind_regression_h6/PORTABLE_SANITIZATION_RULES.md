# Portable sanitization rules

Archive entry names must be relative, normalized, nonempty, nonhidden, unique,
and free of traversal.  No cache, temporary, build-log, source-project, or
reference-stage material is allowed.

All staged text, filenames, ZIP names, and PDF metadata are scanned for Windows
and POSIX absolute paths, user/home/cache/temp paths, accounts, hostnames,
project identity, correction history, internal terminals, old scores, old
reviews, and role-crossing content.  Legitimate DOI, arXiv, and official HTTPS
links are permitted.  Any unexplained hit sends that build to a clearly named
`DO_NOT_DISTRIBUTE` directory and forbids silent overwrite.

Each archive carries an embedded manifest.  A separately hashed external
manifest and provenance ledger are generated.  Fresh extraction into a new
temporary directory must reproduce every entry hash and the exact whitelist.

