# Contributing

Open an issue with a minimal example, expected result and actual result. Use synthetic text to protect private data. Discuss larger changes before coding. Fork the repository, work on a branch and submit a focused pull request with tests and a short explanation. Include before and after screenshots for interface changes.

## Useful first changes

- Detect reversed subtitle timings and report the cue number. Include tests for adjacent cues.
- Add an Urdu interface with right-to-left layout while keeping timestamp fields left-to-right.
- Support safe JSON formatting that preserves large integer literals.
- Add a CSV reader with tests for escaped quotes and multiline cells.

Keep the offline workflow intact. Use native controls, keyboard navigation and readable error messages. Test narrow screens and avoid network requests.
