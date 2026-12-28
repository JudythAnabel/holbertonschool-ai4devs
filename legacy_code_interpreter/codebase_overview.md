# Codebase Overview - jQuery 1.12.4

## Project
jQuery is a JavaScript library for selecting and changing HTML elements, handling events, animations and Ajax requests in the browser. Version **1.12.4** is the last release of the **1.x branch**, the line that still supports Internet Explorer 6, 7 and 8. Many older websites still load it today.

## Age
- First public release (jQuery 1.0): August 2006.
- Version analyzed (1.12.4): released May 20, 2016, about 10 years of accumulated code.
- jQuery 3.0 was released in June 2016; the 1.x branch received no further releases after 1.12.4, so it is **end-of-life**.

## Size

| Part | Files | Lines of code |
| --- | --- | --- |
| Built library `dist/jquery.js` | 1 | 11,008 lines (about 7,100 without blank lines and comments) |
| Source modules `src/` | 95 | 9,494 |
| Bundled selector engine `external/sizzle` (Sizzle 2.2.1) | 1 | 2,143 |

Language: JavaScript (ES3/ES5 style, written to run in very old browsers).

## Dependencies
- **Runtime**: none declared (`"dependencies": {}` in `package.json`).
- **Bundled**: Sizzle 2.2.1, the CSS selector engine, copied into the build.
- **Browser APIs**, including IE-only ones: `ActiveXObject` for Ajax and XML parsing, `attachEvent`, and `execScript`.
- **Build and test tooling** (`devDependencies`, all outdated): Grunt 0.4.5, grunt-babel 5.0.1, grunt-contrib-uglify 0.9.2, JSHint (grunt-contrib-jshint 0.11.2), JSCS 2.1.0 (deprecated tool), QUnit 1.17.1, Sinon 1.12.2, jsdom 5.6.1, RequireJS 2.1.17, npm 2.1.12.

## Architecture
- A UMD wrapper exports jQuery as a CommonJS module or as the globals `window.jQuery` and `window.$`.
- The source is split into AMD modules (core, selector, traversing, callbacks, deferred, data, queue, attributes, event, manipulation, css, ajax, effects, offset, dimensions, deprecated) that Grunt concatenates into a single file.
- Almost everything hangs off one global object (`jQuery` / `$`), and many functions accept several kinds of arguments and decide what to do at run time.

## Issues
- **End-of-life with known security vulnerabilities**: CVE-2015-9251, CVE-2019-11358, CVE-2020-11022 and CVE-2020-11023 are only fixed in later versions (3.0.0, 3.4.0 and 3.5.0).
- **Old-browser workarounds everywhere**: 191 lines mention IE, and browser feature checks (`support.*`) appear on 95 lines, which is dead weight in modern browsers.
- **Deprecated APIs still shipped**: `.size()`, `.andSelf()`, `jQuery.parseJSON()` and the `.selector` property.
- **Non-standard promises**: `jQuery.Deferred` does not follow the Promises/A+ standard (fixed in 3.0).
- **Global namespace**: `$` can conflict with other libraries or another jQuery version (`jQuery.noConflict()` exists for this).
- **Outdated tooling**: the build and test setup depends on versions of Grunt, Babel and jsdom from 2015 that are unlikely to install cleanly on current Node.js.
