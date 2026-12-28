# Risk Assessment – jQuery 1.12.4

| Risk | Severity | Notes | Mitigation |
| --- | --- | --- | --- |
| XSS when inserting HTML (CVE-2020-11022, CVE-2020-11023) | High | `htmlPrefilter` rewrites HTML with a regex (lines 5874, 6129), so sanitized HTML passed to `.html()`, `.append()` and similar methods can execute code | Upgrade to 3.5+; never pass untrusted HTML to manipulation methods; use `textContent` |
| Prototype pollution in deep `jQuery.extend` (CVE-2019-11358) | High | No check for `__proto__` (line 175); merging untrusted JSON can change `Object.prototype` for the whole page | Upgrade to 3.4+; validate input; use `structuredClone()` |
| Automatic execution of cross-domain Ajax responses (CVE-2015-9251) | High | The `"text script"` converter runs `jQuery.globalEval()` on responses served as `text/javascript` (line 10371) | Upgrade to 3.0+; always set `dataType`; prefer `fetch()` |
| End-of-life version | High | Last 1.x release was in May 2016; no security fixes will ever be published for this branch | Plan a migration to the current jQuery version or to native DOM APIs |
| Synchronous XHR in `jQuery._evalUrl` | Medium | Loads scripts with `async: false` (line 9901), freezing the page; browsers deprecate synchronous XHR on the main thread | Avoid inserting HTML that contains `<script src>`; load scripts explicitly |
| Non-standard Deferred / promises | Medium | `jQuery.Deferred` is not Promises/A+ compliant (line 3386); errors in callbacks are not caught | Wrap jQuery promises in native `Promise` at the boundary |
| Outdated build and test toolchain | Medium | Grunt 0.4.5, Babel 5, JSCS (deprecated) and jsdom 5 make it hard to rebuild or run the test suite | Use the published file as-is, or migrate to a maintained version |
| Global namespace conflicts | Medium | Exposes `window.$` and `window.jQuery`; clashes with other libraries or a second jQuery version | Use `jQuery.noConflict()` and keep a single version per page |
| Legacy IE code paths | Low | `ActiveXObject`, `attachEvent` and `execScript` branches (191 lines mention IE) add size and untested code in modern browsers | Drop with a 3.x upgrade |
| Deprecated APIs | Low | `.size()`, `.andSelf()`, `jQuery.parseJSON()` and `.selector` are removed in later versions, which breaks code during an upgrade | Run jQuery Migrate to find usages before upgrading |
