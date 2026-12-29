// iOS Scripting 风格示例：拉取最新一期并拼成编号列表（仿 DailyBrief）
const BASE = "https://raw.githubusercontent.com/daady-zh/Aviation-news/main";
async function loadLatest() {
  const res = await fetch(`${BASE}/data/latest.json`, { timeout: 8 });
  if (!res.ok) throw new Error("HTTP " + res.status);
  const issue = await res.json();
  return {
    date: issue.date,
    news: issue.items.map((it) => `【${it.category_label}】${it.title}。${it.summary}`),
    tip: issue.tip || "",
  };
}
