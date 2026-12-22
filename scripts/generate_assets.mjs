import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parse } from "csv-parse/sync";
import writeExcelFile from "write-excel-file/node";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const reportDir = path.join(root, "reports", "advanced-packaging-materials");
const assetDir = path.join(reportDir, "assets");
const outputDir = path.join(reportDir, "output");
const rootOutputDir = path.join(root, "output");
fs.mkdirSync(assetDir, { recursive: true });
fs.mkdirSync(outputDir, { recursive: true });
fs.mkdirSync(rootOutputDir, { recursive: true });

const palette = {
  ink: "#14213D",
  teal: "#2A9D8F",
  tealDark: "#1F776E",
  gold: "#E9C46A",
  coral: "#E76F51",
  blue: "#457B9D",
  paleBlue: "#DDEAF1",
  paleTeal: "#DDF1EC",
  paleGold: "#F8EFCF",
  paleCoral: "#F8DDD5",
  paper: "#F7F8FA",
  white: "#FFFFFF",
  gray: "#5F6B7A",
  line: "#D6DBE1"
};

function escapeXml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function wrap(text, width = 22) {
  const words = String(text).split(/\s+/);
  const lines = [];
  let line = "";
  for (const word of words) {
    if ((line + " " + word).trim().length > width && line) {
      lines.push(line);
      line = word;
    } else {
      line = (line + " " + word).trim();
    }
  }
  if (line) lines.push(line);
  return lines;
}

function multiline(x, y, text, options = {}) {
  const {
    width = 24,
    lineHeight = 20,
    size = 16,
    fill = palette.ink,
    weight = 500,
    anchor = "start"
  } = options;
  return wrap(text, width)
    .map(
      (line, index) =>
        `<text x="${x}" y="${y + index * lineHeight}" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}">${escapeXml(line)}</text>`
    )
    .join("");
}

function industryChain(lang) {
  const zh = lang === "zh";
  const title = zh ? "先进封装材料：工艺链与价值位置" : "Advanced Packaging Materials: Process Chain and Value Position";
  const subtitle = zh
    ? "材料在基板、互连、薄晶圆处理、封装保护与散热界面形成重复需求"
    : "Materials create repeat demand across substrates, interconnects, thin-wafer handling, protection and thermal interfaces";
  const stages = zh
    ? [
        ["01 基板与积层", ["ABF", "积层胶膜", "低 CTE / 低损耗"]],
        ["02 凸点与 RDL", ["光刻胶", "电镀液", "CMP / 清洗 / 剥离"]],
        ["03 薄晶圆处理", ["临时键合", "载片支撑", "清洁解键合"]],
        ["04 芯片集成", ["底部填充", "芯片粘接", "EMC / 扇出塑封"]],
        ["05 散热与结构", ["热界面材料", "盖板粘接", "加强件保护"]]
      ]
    : [
        ["01 Substrate", ["ABF", "Build-up film", "Low CTE / low loss"]],
        ["02 Bump & RDL", ["Photoresist", "Plating", "CMP / clean / strip"]],
        ["03 Thin wafer", ["Temporary bond", "Carrier support", "Clean release"]],
        ["04 Die integration", ["Underfill", "Die attach", "EMC / fan-out"]],
        ["05 Thermal & structure", ["Thermal interface", "Lid adhesive", "Stiffener"]]
      ];
  const apps = zh
    ? ["2.5D / 3D", "HBM", "Chiplet", "扇出型封装", "高性能计算与汽车电子"]
    : ["2.5D / 3D", "HBM", "Chiplet", "Fan-out", "HPC and automotive"];
  const source = zh
    ? "来源：公司年度报告与技术页面，作者整理。研究口径与证据见 source_log.csv。"
    : "Source: company annual reports and technical pages, author's synthesis. Definitions and evidence are in source_log.csv.";

  let body = "";
  const startX = 70;
  const gap = 225;
  stages.forEach((stage, i) => {
    const x = startX + i * gap;
    const fill = [palette.paleBlue, palette.paleTeal, palette.paleGold, palette.paleCoral, "#E8E3F3"][i];
    body += `<rect x="${x}" y="190" width="195" height="280" rx="18" fill="${fill}" stroke="${palette.line}"/>`;
    body += `<circle cx="${x + 34}" cy="225" r="20" fill="${[palette.blue, palette.teal, "#B88728", palette.coral, "#7251B5"][i]}"/>`;
    body += `<text x="${x + 34}" y="231" font-size="17" font-weight="800" fill="${palette.white}" text-anchor="middle">${i + 1}</text>`;
    body += multiline(x + 66, 232, stage[0].replace(/^\d+\s*/, ""), { width: 17, size: 17, weight: 800 });
    stage[1].forEach((item, j) => {
      body += `<rect x="${x + 20}" y="${270 + j * 55}" width="155" height="40" rx="10" fill="${palette.white}" stroke="${palette.line}"/>`;
      body += multiline(x + 97, 295 + j * 55, item, { width: 17, lineHeight: 16, size: 14, weight: 650, anchor: "middle" });
    });
    if (i < stages.length - 1) {
      body += `<path d="M ${x + 200} 330 H ${x + 220}" stroke="${palette.gray}" stroke-width="4" marker-end="url(#arrow)"/>`;
    }
  });
  let appRects = "";
  apps.forEach((app, i) => {
    const width = i === apps.length - 1 ? 230 : 170;
    const x = 150 + i * 190;
    appRects += `<rect x="${x}" y="555" width="${width}" height="48" rx="24" fill="${palette.ink}"/>`;
    appRects += `<text x="${x + width / 2}" y="586" font-size="17" font-weight="700" fill="${palette.white}" text-anchor="middle">${escapeXml(app)}</text>`;
  });
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="690" viewBox="0 0 1200 690" role="img" aria-label="${escapeXml(title)}">
  <defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="${palette.gray}"/></marker></defs>
  <rect width="1200" height="690" fill="${palette.paper}"/>
  <text x="60" y="65" font-size="32" font-weight="850" fill="${palette.ink}">${escapeXml(title)}</text>
  <text x="60" y="104" font-size="18" fill="${palette.gray}">${escapeXml(subtitle)}</text>
  ${body}
  <path d="M 70 505 H 1120" stroke="${palette.line}" stroke-width="2"/>
  <text x="70" y="542" font-size="16" font-weight="750" fill="${palette.ink}">${zh ? "下游封装平台" : "Downstream package platforms"}</text>
  ${appRects}
  <text x="60" y="655" font-size="13" fill="${palette.gray}">${escapeXml(source)}</text>
</svg>`;
}

function valueMap(lang) {
  const zh = lang === "zh";
  const title = zh ? "先进封装材料价值池：壁垒、需求与证据强度" : "Advanced Packaging Material Value Pools: Barriers, Demand and Evidence";
  const subtitle = zh
    ? "评级为作者基于一手资料的定性判断；颜色越深，证据或壁垒越强"
    : "Ratings are the author's qualitative assessment from primary evidence; deeper color indicates stronger evidence or barriers";
  const rows = zh
    ? [
        ["ABF 与积层介质", "高", "很高", "高", "较窄", "高"],
        ["EMC / 扇出封装", "较高", "高", "高", "较广", "高"],
        ["底部填充与粘接", "很高", "很高", "高", "中等", "高"],
        ["临时键合 / 解键合", "很高", "很高", "较高", "较窄", "中高"],
        ["热界面材料", "较高", "较高", "高", "较广", "高"],
        ["工艺化学品", "高", "高", "高", "较广", "高"]
      ]
    : [
        ["ABF / build-up", "High", "Very high", "High", "Narrow", "High"],
        ["EMC / fan-out", "High", "High", "High", "Broad", "High"],
        ["Underfill / adhesion", "Very high", "Very high", "High", "Medium", "High"],
        ["Temporary bond / release", "Very high", "Very high", "High", "Narrow", "Med-High"],
        ["Thermal interface", "High", "High", "High", "Broad", "High"],
        ["Process chemistry", "High", "High", "High", "Broad", "High"]
      ];
  const headers = zh
    ? ["材料价值池", "工艺关键性", "验证深度", "需求杠杆", "本地供给广度", "证据强度"]
    : ["Material pool", "Process criticality", "Qualification depth", "Demand leverage", "Local supply breadth", "Evidence strength"];
  const colors = {
    "很高": "#1F776E",
    "Very high": "#1F776E",
    "高": "#4C9F91",
    "High": "#4C9F91",
    "较高": "#83BFB5",
    "Med-High": "#83BFB5",
    "中高": "#83BFB5",
    "中等": "#B8DCD5",
    "Medium": "#B8DCD5",
    "较广": "#9DBFD1",
    "Broad": "#9DBFD1",
    "较窄": "#D5E3EC",
    "Narrow": "#D5E3EC"
  };
  const colX = [55, 365, 510, 655, 800, 955];
  const colW = [310, 145, 145, 145, 155, 145];
  let table = "";
  headers.forEach((h, i) => {
    table += `<rect x="${colX[i]}" y="160" width="${colW[i]}" height="58" rx="8" fill="${palette.ink}"/>`;
    table += multiline(colX[i] + colW[i] / 2, 183, h, { width: 17, lineHeight: 16, size: 14, fill: palette.white, weight: 750, anchor: "middle" });
  });
  rows.forEach((row, r) => {
    const y = 225 + r * 63;
    row.forEach((cell, c) => {
      const fill = c === 0 ? palette.white : colors[cell] || palette.paleBlue;
      const textFill = c === 0 ? palette.ink : ["#1F776E", "#4C9F91"].includes(fill) ? palette.white : palette.ink;
      table += `<rect x="${colX[c]}" y="${y}" width="${colW[c]}" height="55" rx="7" fill="${fill}" stroke="${palette.line}"/>`;
      table += `<text x="${colX[c] + (c === 0 ? 18 : colW[c] / 2)}" y="${y + 34}" font-size="15" font-weight="${c === 0 ? 750 : 700}" fill="${textFill}" text-anchor="${c === 0 ? "start" : "middle"}">${escapeXml(cell)}</text>`;
    });
  });
  const note = zh
    ? "注：评级用于组织研究，不代表市场份额、估值或投资评级。产品功能来自公司页面与年报；商业化证据因公司披露而异。"
    : "Note: ratings organize the research and are not market share, valuation or investment ratings. Product functions come from company pages and annual reports; commercial evidence varies by disclosure.";
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="650" viewBox="0 0 1160 650" role="img" aria-label="${escapeXml(title)}">
  <rect width="1160" height="650" fill="${palette.paper}"/>
  <text x="55" y="62" font-size="31" font-weight="850" fill="${palette.ink}">${escapeXml(title)}</text>
  <text x="55" y="101" font-size="17" fill="${palette.gray}">${escapeXml(subtitle)}</text>
  ${table}
  <text x="55" y="625" font-size="13" fill="${palette.gray}">${escapeXml(note)}</text>
</svg>`;
}

function readCsv(relativePath) {
  const text = fs.readFileSync(path.join(reportDir, relativePath), "utf8");
  return parse(text, {
    columns: true,
    skip_empty_lines: true,
    bom: true,
    relax_column_count: true
  });
}

const financialRows = readCsv("data/company_financials.csv");

function toNumber(value) {
  if (value === "" || value === null || value === undefined) return null;
  const number = Number(String(value).trim());
  return Number.isFinite(number) ? number : null;
}

const chartRows = financialRows
  .map((row) => ({
    company: String(row.company),
    gross: toNumber(row.gross_margin_pct),
    net: toNumber(row.net_margin_pct)
  }))
  .filter((row) => row.gross !== null && row.net !== null)
  .sort((a, b) => b.gross - a.gross);

function financialChart(lang) {
  const zh = lang === "zh";
  const title = zh ? "核心公司毛利率与净利率（FY2025）" : "Gross and Net Margins of Core Comparables (FY2025)";
  const subtitle = zh
    ? "按毛利率排序；集团口径与先进封装纯度不同，图表用于比较盈利结构而非直接排序投资价值"
    : "Sorted by gross margin; group scope and advanced-packaging purity differ, so the chart compares profit structure rather than ranking investment value";
  const legendGross = zh ? "毛利率" : "Gross margin";
  const legendNet = zh ? "净利率" : "Net margin";
  const source = zh
    ? "来源：各公司 FY2025 年度报告或监管披露，作者计算。Sumitomo Bakelite 财年截至 2026-03-31。"
    : "Source: FY2025 annual reports or regulatory filings; author's calculations. Sumitomo Bakelite ends 31 March 2026.";
  const names = {
    "华海诚科": "Hua Hai Cheng Ke",
    "德邦科技": "Darbond",
    "飞凯材料": "Feikai",
    "上海新阳": "Shanghai Sinyang",
    "安集科技": "Anji",
    "晶瑞电材": "Jingrui",
    "联瑞新材": "Lianrui",
    "艾森股份": "Aisen",
    "Sumitomo Bakelite": "Sumitomo Bakelite",
    "Resonac Holdings": "Resonac",
    "Resonac": "Resonac",
    "Entegris": "Entegris",
    "Element Solutions": "Element Solutions"
  };
  const rowH = 38;
  const top = 175;
  const left = 250;
  const chartW = 810;
  const max = 60;
  let body = "";
  chartRows.forEach((row, i) => {
    const y = top + i * rowH;
    const label = zh ? row.company : names[row.company] || row.company;
    body += `<text x="230" y="${y + 17}" font-size="14" font-weight="650" fill="${palette.ink}" text-anchor="end">${escapeXml(label)}</text>`;
    const grossW = (row.gross / max) * chartW;
    const netW = (row.net / max) * chartW;
    body += `<rect x="${left}" y="${y}" width="${chartW}" height="28" rx="5" fill="#E9EDF1"/>`;
    body += `<rect x="${left}" y="${y}" width="${grossW}" height="13" rx="4" fill="${palette.teal}"/>`;
    body += `<rect x="${left}" y="${y + 15}" width="${netW}" height="13" rx="4" fill="${palette.gold}"/>`;
    body += `<text x="${left + grossW + 7}" y="${y + 11}" font-size="12" font-weight="700" fill="${palette.tealDark}">${row.gross.toFixed(1)}%</text>`;
    body += `<text x="${left + netW + 7}" y="${y + 27}" font-size="12" font-weight="700" fill="#8A6714">${row.net.toFixed(1)}%</text>`;
  });
  const grid = [0, 10, 20, 30, 40, 50, 60]
    .map((tick) => {
      const x = left + (tick / max) * chartW;
      return `<line x1="${x}" y1="155" x2="${x}" y2="${top + chartRows.length * rowH}" stroke="${palette.line}"/><text x="${x}" y="148" font-size="12" fill="${palette.gray}" text-anchor="middle">${tick}%</text>`;
    })
    .join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="${top + chartRows.length * rowH + 95}" viewBox="0 0 1160 ${top + chartRows.length * rowH + 95}" role="img" aria-label="${escapeXml(title)}">
  <rect width="1160" height="100%" fill="${palette.paper}"/>
  <text x="55" y="60" font-size="31" font-weight="850" fill="${palette.ink}">${escapeXml(title)}</text>
  <text x="55" y="99" font-size="16" fill="${palette.gray}">${escapeXml(subtitle)}</text>
  <rect x="790" y="118" width="16" height="12" rx="3" fill="${palette.teal}"/><text x="814" y="130" font-size="13" fill="${palette.ink}">${legendGross}</text>
  <rect x="910" y="118" width="16" height="12" rx="3" fill="${palette.gold}"/><text x="934" y="130" font-size="13" fill="${palette.ink}">${legendNet}</text>
  ${grid}
  ${body}
  <text x="55" y="${top + chartRows.length * rowH + 58}" font-size="13" fill="${palette.gray}">${escapeXml(source)}</text>
</svg>`;
}

fs.writeFileSync(path.join(assetDir, "industry-chain.zh-CN.svg"), industryChain("zh"));
fs.writeFileSync(path.join(assetDir, "industry-chain.en.svg"), industryChain("en"));
fs.writeFileSync(path.join(assetDir, "material-value-map.zh-CN.svg"), valueMap("zh"));
fs.writeFileSync(path.join(assetDir, "material-value-map.en.svg"), valueMap("en"));
fs.writeFileSync(path.join(assetDir, "financial-comparison.zh-CN.svg"), financialChart("zh"));
fs.writeFileSync(path.join(assetDir, "financial-comparison.en.svg"), financialChart("en"));

function sheetSpec(name, rows) {
  const headers = Object.keys(rows[0] || {});
  return {
    sheet: name,
    data: [],
    objects: rows,
    columns: headers.map((header) => ({
      name: header,
      key: header,
      value: (row) => row[header],
      width: Math.min(
        Math.max(
          header.length + 2,
          ...rows.slice(0, 100).map((row) => String(row[header] ?? "").length + 2),
          12
        ),
        48
      )
    })),
    stickyRowsCount: 1,
    stickyColumnsCount: 0
  };
}
const metadata = [
  { field: "Report", value: "Advanced Packaging Materials" },
  { field: "Data cutoff", value: "2026-12-01" },
  { field: "Financial period", value: "FY2025" },
  { field: "Units", value: "Revenue and cash-flow values are local-currency billions; margins and growth are percentages." },
  { field: "Calculation", value: "Gross margin = 1 - cost of sales / revenue; net margin = attributable net income / revenue; operating-cash-flow margin = operating cash flow / revenue." },
  { field: "Scope", value: "Core financial comparison plus a qualitative watchlist; watchlist financials are not filled without a comparable public disclosure." },
  { field: "Disclaimer", value: "Public research only; not investment advice." }
];
await writeExcelFile([
  sheetSpec("Core Financials", readCsv("data/company_financials.csv")),
  sheetSpec("Company Comparison", readCsv("company_comparison.csv")),
  sheetSpec("Material Value Pools", readCsv("data/material_value_pool.csv")),
  sheetSpec("Source Log", readCsv("source_log.csv")),
  sheetSpec("Read Me", metadata)
]).toFile(path.join(outputDir, "company_comparison.xlsx"));
fs.copyFileSync(
  path.join(outputDir, "company_comparison.xlsx"),
  path.join(rootOutputDir, "company_comparison.xlsx")
);

console.log("Generated SVGs and company_comparison.xlsx");

