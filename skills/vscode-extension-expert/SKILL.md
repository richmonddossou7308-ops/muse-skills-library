---
name: vscode-extension-expert
description: Expert-level guidance for VS Code extension development. Use when implementing extension features, debugging extension code, designing WebView UIs, implementing Language Server Protocol features, or optimizing extension performance and publishing.
---

# VS Code Extension Expert

## When to use
- Creating a new VS Code extension or adding features to an existing one.
- WebView panels, tree views, commands, settings, language support (LSP).
- Debugging activation, performance, or publishing to the Marketplace/Open VSX.

## Free tier honesty
- VS Code itself is free; the editor is open source (Code - OSS), Microsoft's
  build adds proprietary bits and the Marketplace.
- Publishing to the Visual Studio Marketplace needs a free Microsoft/Azure
  DevOps account and a publisher; no card. Open VSX (used by VSCodium and
  code-server) is the free alternative registry.
- Copilot features inside VS Code are a separate GitHub subscription/free
  tier with limits; extension development does not require Copilot.

## Extension anatomy
```
my-extension/
  package.json        # manifest: contributes, activationEvents, engines.vscode
  src/extension.ts    # activate() / deactivate()
  .vscode/launch.json # F5 debug configuration
```
```ts
import * as vscode from 'vscode';
export function activate(context: vscode.ExtensionContext) {
  const cmd = vscode.commands.registerCommand('myExt.hello', () => {
    vscode.window.showInformationMessage('Hello from my extension');
  });
  context.subscriptions.push(cmd); // always dispose via subscriptions
}
export function deactivate() {}
```

## Activation events
- Prefer specific events: `onCommand:myExt.hello`, `onLanguage:python`,
  `onView:myView`, `workspaceContains:**/my.config.json`.
- Avoid `*` (activates on startup) unless truly necessary; it slows VS Code.
- Modern VS Code auto-generates activation for commands/views declared in
  `contributes`, so many extensions need no explicit `activationEvents`.

## Contribution points
- `commands`, `menus`, `keybindings`, `configuration` (settings with defaults
  and descriptions), `viewsContainers`/`views`, `languages`, `grammars`,
  `snippets`, `themes`, `taskDefinitions`, `debuggers`.
- Declare `engines.vscode` to the oldest version you actually test against.

## WebViews securely
- Set a strict Content-Security-Policy with a nonce; never inline untrusted HTML.
- `enableScripts: true` only when needed; communicate via `postMessage` with
  a typed message protocol, validate every message from the WebView.
- Use `webview.asWebviewUri()` for local resources and restrict
  `localResourceRoots`.

## Language Server Protocol
- Split client (extension) and server (separate process) with
  `vscode-languageclient`; the server can be reused by other editors.
- Register providers (hover, completion, diagnostics) directly for simple
  cases; move to LSP when analysis is heavy or multi-editor.

## Testing and publishing
- `@vscode/test-electron` / `@vscode/test-cli` run integration tests in a
  real VS Code instance; unit-test pure logic outside the host.
- Package with `vsce package`, publish with `vsce publish` (Marketplace) or
  `ovsx publish` (Open VSX). Keep README, icon (128x128), categories and
  changelog updated; never ship secrets or `node_modules` bloat (`.vscodeignore`).

## Source
Condensed text-only recovery from s-hiraoku/vscode-sidebar-terminal vscode-extension-expert (524 lines, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
