// Minimal CDP client for a locally launched, visible Chromium (no stealth, no automation flags).
// Usage:
//   node cdp.mjs status                 -> url, title, first 600 chars of page text
//   node cdp.mjs nav <url>              -> navigate, wait for load, then status
//   node cdp.mjs text [maxChars]        -> document.body.innerText
//   node cdp.mjs json <url>             -> fetch(url) from the page context (same-origin, with cookies), print body
const PORT = 9222;

async function pageSocket() {
  const tabs = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
  const page = tabs.find((t) => t.type === "page");
  if (!page) throw new Error("no page tab");
  return page.webSocketDebuggerUrl;
}

async function session() {
  const ws = new WebSocket(await pageSocket());
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let id = 0;
  const pending = new Map();
  const listeners = [];
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const { res, rej } = pending.get(msg.id);
      pending.delete(msg.id);
      msg.error ? rej(new Error(msg.error.message)) : res(msg.result);
    } else if (msg.method) {
      listeners.forEach((l) => l(msg));
    }
  };
  const send = (method, params = {}) =>
    new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); });
  const evaluate = async (expression) => {
    const r = await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || "eval error");
    return r.result.value;
  };
  return { ws, send, evaluate, listeners };
}

const [cmd, arg] = process.argv.slice(2);
const s = await session();
const status = async () =>
  s.evaluate(`JSON.stringify({url: location.href, title: document.title, text: document.body ? document.body.innerText.slice(0, 600) : ""}, null, 1)`);

try {
  if (cmd === "status") {
    console.log(await status());
  } else if (cmd === "nav") {
    await s.send("Page.enable");
    const loaded = new Promise((res) => s.listeners.push((m) => m.method === "Page.loadEventFired" && res()));
    await s.send("Page.navigate", { url: arg });
    await Promise.race([loaded, new Promise((r) => setTimeout(r, 20000))]);
    console.log(await status());
  } else if (cmd === "text") {
    const n = Number(arg || 50000);
    console.log(await s.evaluate(`document.body.innerText.slice(0, ${n})`));
  } else if (cmd === "eval") {
    const v = await s.evaluate(arg);
    console.log(typeof v === "string" ? v : JSON.stringify(v, null, 1));
  } else if (cmd === "json") {
    console.log(await s.evaluate(`fetch(${JSON.stringify(arg)}, {credentials: "include"}).then(r => r.status + "\\n" + r.text()).then(x => x)`));
  } else {
    console.error("usage: status | nav <url> | text [max] | json <url>");
    process.exitCode = 2;
  }
} finally {
  s.ws.close();
}
