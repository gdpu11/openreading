# Contributing

Small, focused fixes and reproducible bug reports are welcome. English and Chinese are both welcome.

For a bug report, use the [issue template](https://github.com/gdpu11/openreading/issues/new?template=bug_report.md) and include the release tag or source commit, operating system, document format, reproduction steps and expected/actual results. The current source and downloadable preview may have different features; check the [download notes](docs/native-clients.md#downloads) first. Report vulnerabilities [privately](SECURITY.md#reporting-a-vulnerability).

For a code change:

1. Reproduce problems using a generated fixture or a document you can legally share. Do not upload private books, deployment files, API keys or a real library database.
2. Read `docs/architecture.md`, keep changes scoped and add meaningful regression coverage for behavior changes, especially data loss, file access and synchronization.
3. Run `python3 scripts/test-export-public-source.py`, `npm test`, `npm run build`, `go vet ./...` and `go test ./...`. Run `npm run test:desktop-packaging` for packaging changes, and the relevant browser/native tests when changing reader behavior or IPC. List any checks you could not run.
4. Describe the problem, resulting behavior, validation and remaining limitations in your pull request.

Use the MIT license for contributions. Dependencies and redistributed notices keep their original licenses. Do not add private runtime data or generated test evidence to Git.
