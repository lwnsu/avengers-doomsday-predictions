// Collect posts from a Reddit /new feed page by scrolling (the feed recycles DOM nodes, so collect per step).
// Run in the page via: node tools/cdp.mjs eval "$(cat tools/reddit-feed.js)"
(async () => {
  const cutoff = new Date(window.__CUTOFF || "2026-11-22T12:00:00Z"); // set window.__CUTOFF first to change
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const seen = new Map();
  const grab = () => document.querySelectorAll("shreddit-post").forEach((p) => {
    const id = p.getAttribute("id");
    if (!seen.has(id)) seen.set(id, {
      title: p.getAttribute("post-title"), permalink: p.getAttribute("permalink"),
      created: p.getAttribute("created-timestamp"), score: +p.getAttribute("score"),
      comments: +p.getAttribute("comment-count"), author: p.getAttribute("author"),
      domain: p.getAttribute("domain"), href: p.getAttribute("content-href"),
      flair: ((p.querySelector("shreddit-post-flair") || {}).innerText || "").trim(),
    });
  });
  window.scrollTo(0, 0); await sleep(1500);
  for (let i = 0; i < 80; i++) {
    grab();
    const oldest = Math.min(...[...seen.values()].map((x) => +new Date(x.created)));
    if (oldest < +cutoff) break;
    window.scrollBy(0, 1800);
    await sleep(1800);
  }
  grab();
  return JSON.stringify([...seen.values()]);
})()
