// Browser / Node 18+ example
const BASE = "https://raw.githubusercontent.com/daady-zh/Aviation-news/main";
const issue = await (await fetch(`${BASE}/data/latest.json`)).json();
console.log(issue.date, issue.items.length, "条");
for (const it of issue.items) {
  console.log(`[${it.category_label}] ${it.title}（${it.source_name} ${it.published_at}）`);
}
