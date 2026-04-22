# CHANGELOG


## [0.1.1] - 2026-04-22
### Security
- Bump `black` from `^24.4.2` to `^26.3.1` to address arbitrary file writes from unsanitized user input in cache file name handling (GHSA, high).
- Bump `pytest` from `^8.3.1` to `^9.0.3` to address vulnerable tmpdir handling (GHSA, medium).
- Regenerate `poetry.lock` to pull `requests` to `2.33.1`, resolving `.netrc` credential leak via malicious URLs and insecure temp file reuse in `extract_zipped_paths()` (GHSA, medium).
- Regenerate `poetry.lock` to pull `urllib3` to `2.6.3`, resolving decompression-bomb safeguard bypass on HTTP redirects, unbounded decompression-chain links, improper handling of highly compressed data, and missing browser/Node.js redirect controls (GHSA, high/medium).
- Regenerate `poetry.lock` to pull `Pygments` to `2.20.0`, resolving ReDoS via inefficient GUID-matching regex (GHSA, low).

## [0.1.0] - 2025-04-23
### Added
- Creating a new PoC to answer an Upwork job posting.