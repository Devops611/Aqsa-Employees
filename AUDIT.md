# Standalone source audit
- Fixed missing submenu destinations, legacy routes, missing FAQ and news route, initial RTL metadata, theme persistence, position preselection, narrow grid sizing and missing frame/permissions headers.
- Added staging noindex and robots exclusion (not access control), navigation-only search and expanded HTTP regression coverage.
- Existing ERP API remains fail-closed; no adapter endpoint or credentials invented. No actual ERP source, schema, contract or runtime supplied.
- Open: full translations (submenu/body English), official branding/media/contact/legal content, CMS, secure authentication, OTP, submissions, document storage, PDF/QR, portals, worker and all ERP integration. Browser test blocked; no full security audit or 80-scenario acceptance.
- 103 original requirement rows preserved. Partial statuses remain conservative; FAQ and search are standalone partial implementations. No phase or release acceptance.
