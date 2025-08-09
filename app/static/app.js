const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

const table = $("#dataTable");
const pre = $("#view-json");

const tabs = $$(".tab");
tabs.forEach((b) => {
  b.addEventListener("click", () => {
    tabs.forEach((x) => x.classList.remove("active"));
    b.classList.add("active");
    const target = b.dataset.tab;
    $$(".view").forEach((v) => v.classList.remove("active"));
    $("#view-" + target).classList.add("active");
  });
});

$("#controls").addEventListener("submit", async (e) => {
  e.preventDefault();
  const form = new FormData(e.target);
  const params = new URLSearchParams();

  const count = form.get("count") || "5";
  const locale = form.get("locale") || "tr_TR";
  const seed = form.get("seed");
  params.set("count", count);
  params.set("locale", locale);
  if (seed) params.set("seed", seed);

  $$("#controls input[name='fields']:checked").forEach((ch) => {
    params.append("fields", ch.value);
  });

  const url = `/v1/generate?${params}`;
  const res = await fetch(url);
  const json = await res.json();

  pre.textContent = JSON.stringify(json, null, 2);

  const rows = json.data || [];
  renderTable(rows);
});

function renderTable(rows) {
  if (!rows.length) {
    table.innerHTML = "<tr><td>Sonuç yok</td></tr>";
    return;
  }
  const cols = Object.keys(rows[0]);

  let thead =
    "<thead><tr>" +
    cols.map((c) => `<th>${escapeHtml(c)}</th>`).join("") +
    "</tr></thead>";
  let tbody =
    "<tbody>" +
    rows
      .map((r) => {
        return (
          "<tr>" +
          cols
            .map((c) => `<td>${escapeHtml(String(r[c] ?? ""))}</td>`)
            .join("") +
          "</tr>"
        );
      })
      .join("") +
    "</tbody>";

  table.innerHTML = thead + tbody;
}

function escapeHtml(s) {
  return s.replace(
    /[&<>'"]/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;" }[
        c
      ])
  );
}

$("#copyJson").addEventListener("click", () => {
  navigator.clipboard.writeText(pre.textContent || "{}");
});

$("#downloadJson").addEventListener("click", () => {
  downloadFile(pre.textContent || "{}", "data.json", "application/json");
});

$("#downloadCsv").addEventListener("click", () => {
  let data = {};
  try {
    data = JSON.parse(pre.textContent || "{}");
  } catch {}
  const rows = data.data || [];
  if (!rows.length) return;

  const cols = Object.keys(rows[0]);
  const csv = [cols.join(",")]
    .concat(rows.map((r) => cols.map((c) => csvCell(r[c])).join(",")))
    .join("\n");

  downloadFile(csv, "data.csv", "text/csv");
});

function csvCell(val) {
  const s = (val == null ? "" : String(val)).replace(/"/g, '""');
  return `"${s}"`;
}

function downloadFile(content, filename, type) {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}
$("#controls").dispatchEvent(new Event("submit"));
