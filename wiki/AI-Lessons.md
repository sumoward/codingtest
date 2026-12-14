# AI Lessons Learned — codingtest

This page captures what I learned while building, modernizing, and testing **codingtest** with AI coding tools.

## Key Takeaways

- Refactoring an older Flask layout into an app factory with AI made the project immediately testable and clean to reuse for future coding assessments.
- Pairing AI modernization with automated dependency updates and CI checks caught outdated packages (like `markupsafe`) before they became security debt.
- Keeping the starter minimal ensured every file earns its place when spinning up a new service under time pressure.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
