---
name: vscode-webview-expert
description: Guidance for implementing VS Code WebView features: panels, secure CSP policies, extension-WebView communication, state persistence, performance and debugging. Use when creating or fixing VS Code WebView UIs.
---

# VS Code WebView Expert

## When to use
- Creating WebView panels or sidebar WebViews in a VS Code extension.
- Fixing CSP errors, blank panels, message-passing bugs, state loss on reload.
- Optimizing WebView performance or theming it like native VS Code UI.

## Panel creation
```ts
const panel = vscode.window.createWebviewPanel(
  'myView', 'My View', vscode.ViewColumn.One,
  {
    enableScripts: true,
    retainContextWhenHidden: false, // true costs memory; prefer state restore
    localResourceRoots: [vscode.Uri.joinPath(context.extensionUri, 'media')],
  }
);
panel.webview.html = getHtml(panel.webview, context.extensionUri);
```

## Content Security Policy (non-negotiable)
```html
<meta http-equiv="Content-Security-Policy"
  content="default-src 'none';
           style-src ${webview.cspSource} 'unsafe-inline';
           script-src 'nonce-${nonce}';
           img-src ${webview.cspSource} https: data:;">
```
- Generate a fresh random nonce per render; put it on every script tag.
- Load scripts/styles via `webview.asWebviewUri()`; never use `file://` URLs.
- Treat all data injected into HTML as untrusted: escape it.

## Message protocol
```ts
// Extension -> WebView
panel.webview.postMessage({ type: 'update', payload });
// WebView -> Extension
const vscode = acquireVsCodeApi();
vscode.postMessage({ type: 'ready' });
// Extension side: validate shape before acting
panel.webview.onDidReceiveMessage(msg => {
  if (msg?.type === 'ready') { /* send initial state */ }
});
```
- Call `acquireVsCodeApi()` exactly once and cache the object.
- Use a small typed union of message types; ignore unknown types.

## State persistence
- `vscode.setState(obj)` / `vscode.getState()` inside the WebView survives
  panel hide/show and window reload (serialized, keep it small).
- For durable data use `context.workspaceState` / `globalState` on the
  extension side, or files in `context.storageUri`.
- Restore UI from state on load instead of `retainContextWhenHidden: true`.

## Theming
- Use VS Code CSS variables: `--vscode-editor-background`,
  `--vscode-foreground`, `--vscode-button-background`, `--vscode-focusBorder`.
- Respect `body.vscode-dark` / `vscode-light` / `vscode-high-contrast` classes.
- Use codicons (`@vscode/codicons`) for icons that match native UI.

## Debugging and pitfalls
- Command Palette: "Developer: Open Webview Developer Tools".
- Blank panel = usually CSP blocking the script or a wrong resource URI.
- Dispose listeners with the panel (`panel.onDidDispose`), and handle
  `onDidChangeViewState` to pause timers when hidden.
- One panel per logical view: reveal the existing panel instead of stacking.

## Source
Condensed text-only recovery from s-hiraoku/vscode-sidebar-terminal vscode-webview-expert (876 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
