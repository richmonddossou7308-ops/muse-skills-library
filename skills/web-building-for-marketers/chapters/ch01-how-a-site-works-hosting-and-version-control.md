# Chapter 1: How a Site Works, Hosting, Deployment and Version Control

## Purpose
People who build and maintain small sites need one mental map before any tool: what runs where, what a host can and cannot do, how a change reaches the public address and how to undo it. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 1.1 Three layers, two places where code runs

- **Principle**: A page separates three jobs: HTML gives structure and meaning, CSS gives appearance and layout, JavaScript gives behaviour. Code in the browser runs on the visitor's device; code on a server runs on a server. JavaScript can run in both places.
- **How it works**: The browser downloads the HTML, then the stylesheet and script files it links, and builds the page. Anything that must be stored or processed for all visitors (a saved form, a login, a payment) cannot live only in browser code, because each visitor has a separate copy of that code.
- **Moves**: Build structure first, then style, then behaviour. Start every site folder with an `index.html` as the main page and add the other layers through linked files. For each piece of logic ask "does this need to be the same for everybody, or secret?"; if yes it belongs on a server or in an external service.
- **Evidence**: primary-source (web platform documentation); platform-statement.
- **Trade-off**: Keeping the layers in separate files costs a few extra requests and a little discipline, and pays back in maintenance (one stylesheet styles many pages).
- **Does not hold when**: A one-off single page where inline style and script are faster to hand over; accept the maintenance cost knowingly.

## 1.2 Static hosting versus a server

- **Principle**: Static hosting serves files exactly as they are and cannot run server-side code. A site made only of HTML, CSS and JavaScript fits it; anything that receives or stores data (a contact form, a mailing list sign-up) needs an external service or a backend.
- **How it works**: A visitor request returns a file. With a server, the request can run code first (read a database, check a login, send an email) and return the result.
- **Moves**: List what the site must do and map each need to a service: stored data and login need a managed database with access rules; a web interface needs hosting; an action triggered by an event needs an automation tool. Start with the smallest set. Note which features are specific to one platform before depending on them, because moving later gets harder.
- **Evidence**: platform-statement; general (stack choice by need).
- **Trade-off**: A static site is cheap, fast and has a small attack surface, but every dynamic feature adds a third-party dependency; a server gives freedom and adds maintenance and security duties.
- **Does not hold when**: The site is mostly content that editors change daily; then a content system (see ch10) fits better than hand-edited files.

## 1.3 Paths, deploying and checking the live address

- **Principle**: A site that works from a folder on one machine can break at its public address, usually because of a wrong path.
- **How it works**: Relative or root paths keep links, styles and scripts working from any folder and after a change of domain. A blank page or missing styles after publishing usually points to a path that was only valid locally.
- **Moves**: Use relative or root paths. After every deploy, open the live address on a phone and on a desktop, check that styles and scripts load, and follow the real user path (arrive, fill the form, confirm the result arrives). Keep a test version separate from the live one so visitors receive only tested versions. Use test accounts and test data so live data stays clean.
- **Evidence**: general (practitioner check); platform-statement.
- **Trade-off**: A full live walk-through takes minutes on every release; skipping it is cheap until the day a form silently stops working.
- **Does not hold when**: Never; scale the check to the risk (a typo fix needs a glance, a checkout change needs the full path).

## 1.4 Rollback and build-time values

- **Principle**: A hosted deployment can usually be rolled back to the previous production version when a new one fails; rolling back code does not undo database changes.
- **How it works**: Each deployment is kept as a separate version. Values that the browser needs and that are public are often embedded at build time, so a value that is missing in the browser usually needs a new build after it is set; a change applies only to new deployments.
- **Moves**: Keep the previous production deployment available. If a launch breaks, roll back first, then fix in a preview deployment. Keep separate variables for production, preview and development, and redeploy after changing one. Plan separately for data changes.
- **Evidence**: platform-statement. Build-time behaviour is specific to the framework and the host; check their documentation.
- **Trade-off**: Preview environments add steps; they remove the habit of editing the live site.
- **Does not hold when**: The host does not keep earlier versions; then take your own backup before each release.

## 1.5 Version control as the safety net

- **Principle**: Version control keeps the history of changes, lets you work on a copy and makes every earlier version recoverable. This matters most when a person or an AI rewrites many files at once.
- **How it works**: Git stores a snapshot of the whole project at each commit (unchanged files are references to earlier copies) and most operations work locally, so history can be read and committed without a network. A changed file moves through three states: modified, staged, committed. Each stored object has a checksum, so a change cannot pass unnoticed.
- **Moves**: Commit before every AI change or risky edit; check the status before committing; keep commits small with clear messages. Do not change the main branch directly: work on a branch and propose the change for review. When several tools or people work on one project, keep one versioned repository synced to a hosted service as the shared fixed point, so you can switch tool and roll back damage. If a builder tool and a coding agent edit the same repository, agree a clear rule for each side (who owns which files, who pulls first), otherwise work can be overwritten.
- **Evidence**: primary-source (storage model, three states); platform-statement (branch and review recommendation).
- **Trade-off**: Branches and reviews slow a single author; they protect a team or a project that others depend on.
- **Does not hold when**: A single-author personal project may not need reviews, though it still needs commits.

## 1.6 Secrets never go in the repository

- **Principle**: A password, token or private key committed to a repository stays in its history even after the file is deleted.
- **Moves**: Keep credentials in environment variables or the system keychain, outside tracked files, and check the files you are about to commit for secrets. If one leaked, replace the credential, not only the file. Keep the environment folder or file out of version control. More in ch07.
- **Evidence**: general.
- **Trade-off**: A little set-up work per project.
- **Does not hold when**: Never for real credentials; a public, restricted-scope key meant for browsers is a different object (ch07).

## Practical checklist
1. Where does each piece of logic run, and does it need a server?
2. Are paths relative or root paths, and was the live address tested on phone and desktop?
3. Is there a test version, a rollback route and a recent commit?
4. Are secrets outside the repository?

## Common mistakes
- Treating a static host as if it could save form data.
- Testing only locally.
- Editing the live site directly, with no previous version to return to.
- Assuming a public variable changes in the browser without a new build.
