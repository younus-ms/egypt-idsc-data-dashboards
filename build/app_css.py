CSS = r"""
:root{
  --bg:#f6f7f9; --card:#ffffff; --ink:#12212e; --muted:#5b6b7a; --line:#e2e7ec;
  --accent:#0f6b5c; --accent2:#b4552d; --gold:#b8860b; --good:#1f7a4d; --bad:#a83232;
  --shadow:0 1px 2px rgba(16,32,48,.06),0 8px 24px rgba(16,32,48,.06);
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg);color:var(--ink);
  font-family:"Segoe UI",Tahoma,"Noto Naskh Arabic",Arial,sans-serif;font-size:15px;line-height:1.55}
html[dir=rtl] body{font-family:"Segoe UI",Tahoma,"Noto Naskh Arabic",Arial,sans-serif}
a{color:var(--accent)}
header.top{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid var(--line);
  box-shadow:0 1px 0 rgba(0,0,0,.02)}
.topbar{display:flex;align-items:center;gap:14px;padding:10px 18px;flex-wrap:wrap}
.brand{display:flex;flex-direction:column;line-height:1.2}
.brand b{font-size:16px}
.brand span{font-size:12px;color:var(--muted)}
.spacer{flex:1}
.ctrl{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--muted)}
button,select,input{font:inherit}
button{background:#fff;border:1px solid var(--line);border-radius:8px;padding:6px 11px;cursor:pointer;color:var(--ink)}
button:hover{border-color:#c7d1da}
button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
nav.tabs{display:flex;gap:4px;padding:0 14px 8px;flex-wrap:wrap}
nav.tabs button{border-radius:999px;padding:6px 14px;font-size:13.5px}
main{padding:18px;max-width:1180px;margin:0 auto;overflow-x:hidden}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:0 0 16px;box-shadow:var(--shadow)}
h1{font-size:22px;margin:4px 0 6px}
h2{font-size:18px;margin:0 0 10px}
h3{font-size:15.5px;margin:14px 0 8px}
p{margin:6px 0}
.sub{color:var(--muted);font-size:13px}
.grid{display:grid;gap:12px}
.g6{grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}
.g2{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}
.kpi{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.kpi .v{font-size:22px;font-weight:700;letter-spacing:.2px}
.kpi .l{font-size:12.5px;color:var(--muted)}
.kpi .d{font-size:12px;color:var(--muted);margin-top:2px}
details.expl{margin:8px 0 0;border:1px dashed #cfd8e0;border-radius:10px;background:#fbfcfd;padding:6px 10px}
details.expl>summary{cursor:pointer;font-size:13px;color:var(--accent);font-weight:600;list-style:none}
details.expl>summary::-webkit-details-marker{display:none}
details.expl>summary:before{content:"▸ ";font-size:12px}
details.expl[open]>summary:before{content:"▾ "}
details.expl .body{font-size:13px;color:#33424f;margin-top:6px}
details.expl .body p{margin:4px 0}
details.expl .body b{color:var(--ink)}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:7px 9px;border-bottom:1px solid var(--line);text-align:start}
th{background:#f2f5f7;font-weight:600;font-size:12.5px;color:#31414f}
tbody tr:hover{background:#fafcfd}
.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.tag{display:inline-block;font-size:11.5px;padding:2px 8px;border-radius:999px;background:#eef4f2;color:#0f6b5c;border:1px solid #d6e6e1}
.tag.warn{background:#fdf3e7;color:#8a5a12;border-color:#f0dcc0}
.chart{width:100%;height:auto;display:block}
.axis{font-size:10.5px;fill:#6b7b89}
.gridline{stroke:#eef1f4}
.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:12.5px;color:var(--muted);margin-top:6px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-inline-end:5px}
.analysis{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:0 0 10px;background:#fff;overflow:hidden}
.analysis .h{display:flex;gap:10px;align-items:baseline}
.analysis .n{font-size:12px;color:#fff;background:var(--accent);border-radius:6px;padding:1px 7px;font-weight:700}
.analysis .t{font-weight:600}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:10px 0}
.figs div{background:#f7f9fa;border:1px solid #edf1f4;border-radius:9px;padding:7px 9px}
.figs .l{font-size:11.5px;color:var(--muted)}
.figs .v{font-size:14.5px;font-weight:600}
.block{margin:8px 0}
.block .k{font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--accent2);font-weight:700}
.block .v{font-size:13.5px}
.formula{font-family:"Cascadia Mono",Consolas,monospace;font-size:12.5px;background:#f5f7f9;border:1px solid #e6ebef;border-radius:8px;padding:7px 9px;direction:ltr;text-align:left;overflow-wrap:anywhere}
html[dir=rtl] .formula{direction:rtl;text-align:right}
.sim{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
.sim .io{display:flex;flex-direction:column;gap:8px}
.sim label{font-size:12.5px;color:var(--muted);display:block}
.sim input,.sim select{width:100%;padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:#fff}
.out{background:#f2f8f6;border:1px solid #d9ece6;border-radius:10px;padding:10px 12px}
.out .big{font-size:20px;font-weight:700;color:#0f6b5c}
.footer{color:var(--muted);font-size:12px;text-align:center;padding:18px}
.pill{display:inline-block;font-size:11.5px;color:#5b6b7a;background:#f0f3f6;border-radius:999px;padding:2px 8px;margin-inline-start:6px}
.src{font-size:12px;color:var(--muted)}
.hidden{display:none !important}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
.note{background:#fdf8ef;border:1px solid #f2e4c8;border-radius:10px;padding:10px 12px;font-size:13px}
.err{background:#fdf1f1;border:1px solid #f0d2d2;border-radius:10px;padding:10px 12px;font-size:13px}
.bar-row{display:grid;grid-template-columns:150px 1fr 70px;gap:8px;align-items:center;font-size:12.5px;margin:3px 0}
.bar-row .b{height:12px;border-radius:3px;background:var(--accent)}
html[dir=rtl] .bar-row{grid-template-columns:150px 1fr 70px}
.bar-row .b.alt{background:var(--accent2)}
.scroll{overflow:auto}
.two{display:grid;grid-template-columns:1.6fr 1fr;gap:16px}
@media (max-width:820px){.two{grid-template-columns:1fr}}
"""
