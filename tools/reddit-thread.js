// Extract a Reddit thread's post body and top-level comments (open the thread with ?sort=top first).
// Run via: node tools/cdp.mjs eval "$(cat tools/reddit-thread.js)"
(async () => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  await sleep(1500);
  const post = document.querySelector("shreddit-post");
  const body = post ? ((post.querySelector('[slot="text-body"]') || {}).innerText || "") : "";
  const comments = [...document.querySelectorAll("shreddit-comment")]
    .filter((c) => c.getAttribute("depth") === "0" || c.getAttribute("depth") === "1")
    .slice(0, 14)
    .map((c) => ({
      depth: +c.getAttribute("depth"), author: c.getAttribute("author"), score: c.getAttribute("score"),
      text: ((c.querySelector('[slot="comment"]') || {}).innerText || "").trim().slice(0, 700),
    }));
  return JSON.stringify({
    title: post && post.getAttribute("post-title"), created: post && post.getAttribute("created-timestamp"),
    score: post && post.getAttribute("score"), href: post && post.getAttribute("content-href"),
    body: body.trim().slice(0, 4000), comments,
  });
})()
