// Refresh turnout, results and voter status every 3 seconds.
const box = document.getElementById("live");

async function refresh() {
  const response = await fetch(box.dataset.url, { cache: "no-store" });
  if (!response.ok || response.redirected) return;
  const data = await response.json();
  if (data.state !== box.dataset.state) return location.reload();
  document.getElementById("voters").textContent = data.voters;
  document.getElementById("voted").textContent = data.voted;
  document.getElementById("turnout").textContent = data.turnout + "%";
  for (const row of data.rows) {
    const line = document.querySelector(`.result[data-id="${row.id}"]`);
    if (!line) continue;
    line.querySelector("progress").max = data.voted || 1;
    line.querySelector("progress").value = row.votes;
    line.querySelector("b").textContent = row.votes;
  }
  const voted = new Set(data.voted_ids);
  for (const cell of document.querySelectorAll(".vote-status")) {
    cell.textContent = voted.has(Number(cell.dataset.uid)) ? "Voted" : "Not voted";
  }
}
setInterval(() => refresh().catch(() => {}), 3000);
