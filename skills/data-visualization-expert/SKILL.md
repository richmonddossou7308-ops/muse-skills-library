---
name: data-visualization-expert
description: Expert guide for data visualization, charts, and dashboards using D3.js, Recharts, Chart.js, Nivo, Tremor, and ECharts. Use when building analytics dashboards or admin panels with charts, creating line/bar/pie/scatter/heatmap/treemap visualizations, implementing real-time updating charts, choosing a charting library, or optimizing chart performance with large datasets (10K+ points). Not for static infographics or 3D spatial visualization.
---

# Data Visualization Expert

## When to use / When NOT to use
Expert guide for data visualization, charts, and dashboards using D3.js, Recharts, Chart.js, Nivo, Tremor, and ECharts. Use when building analytics dashboards or admin panels with charts, creating line/bar/pie/scatter/heatmap/treemap visualizations, implementing real-time updating charts, choosing a charting library, or optimizing chart performance with large datasets (10K+ points). Not for static infographics or 3D spatial visualization.

## Description
Expert guide for building production-quality data visualizations and analytics dashboards. Covers D3.js v7 (low-level SVG/Canvas), Recharts (React-native charts), Chart.js 4 (lightweight canvas), Nivo (D3-powered React components), Tremor (dashboard components), and Apache ECharts. Includes responsive charts, real-time updates, accessibility, large dataset optimization, and dashboard layout patterns.

## Trigger Conditions
- Building analytics dashboards or admin panels with charts.
- Creating data visualizations (line, bar, pie, scatter, heatmap, treemap).
- Implementing real-time updating charts or live data feeds.
- Choosing a charting library for React, Vue, or vanilla JS.
- Optimizing chart performance with large datasets (10K+ data points).

## Library Selection Guide
| Library | Framework | Rendering | Customization | Learning Curve | Best For |
|---|---|---|---|---|---|
| D3.js v7 | Agnostic | SVG/Canvas | ★★★★★ | High | Custom visualizations |
| Recharts | React | SVG | ★★★★ | Low | Standard React charts |
| Nivo | React | SVG/Canvas | ★★★★★ | Medium | Beautiful, animated charts |
| Tremor | React | SVG (Recharts) | ★★★ | Very Low | Dashboards, KPI cards |
| Chart.js 4 | Agnostic | Canvas | ★★★ | Low | Lightweight, simple charts |
| ECharts | Agnostic | Canvas/SVG | ★★★★★ | Medium | Complex, interactive, large data |

**Recommendation:** Use **Tremor** for rapid dashboard prototyping. Use **Recharts** for standard React charts. Use **D3.js** only for highly custom visualizations.

## Core Patterns
### 1. Recharts (React Standard)
Wrap charts in `ResponsiveContainer width="100%" height={400}`; use `CartesianGrid strokeDasharray="3 3"`, axis `tickFormatter` for compact units (e.g. `$${(v/1000).toFixed(0)}K`), styled `Tooltip` with `formatter` returning `[value, label]`, and `Line type="monotone" dot={false} strokeWidth={2}` for dense series.

### 2. Tremor Dashboard Components
Compose dashboards from `Grid numItemsMd={2} numItemsLg={3}`, `Card`, `Text`, `Metric`, `AreaChart` (index + categories + colors + valueFormatter), and `BarList` for ranked lists. KPI cards first, trend chart second, ranked breakdown third.

### 3. Real-Time Chart Updates
Subscribe with `EventSource('/api/metrics/stream')`, append each parsed point keeping only the last N points (`[...prev.slice(-60), point]`), and close the source on unmount. Never let live data grow unbounded in state.

### 4. Large Dataset Optimization
- Use **Canvas** rendering (ECharts, Chart.js) for >5K data points.
- Implement **data aggregation** on the server (downsample to 500-1000 points for display).
- Use **windowed rendering** — only render visible data points.
- Apply **debounced zoom/pan** to prevent excessive re-renders.

### 5. 3D Spatial Visualization & Scientific Grounded Truth
For volumetric, anatomical, geospatial, or scientific datasets:
- **Grounded Truth Protocol**: Verify the chain: **Scientific Claim → Mathematical Model → Rendered Result**. An aesthetic 3D mesh does not certify a scientific claim.
- **Explicit Units & Scale**: Never leave scale ambiguous; render interactive 3D scale bars or known spatial benchmarks.
- **Truthful Controls**: Sliders and toggle states must alter physical parameters in the model, not just trigger decorative visual noise.

## Quality Rules
- Authentic verified metric data only; zero hallucinated statistics. Every number on a dashboard must trace to a real query or dataset.
- Accessible legend contrast and color roles from the design system; tabular numerals (`tabular-nums`) for metrics so digits do not jitter.
- Respect `prefers-reduced-motion` for animated charts.
- State units and scale on every axis; never leave scale ambiguous.

## Verification
- Chart type matches the data question (trend → line/area, comparison → bar, share → pie/treemap, distribution → scatter/heatmap).
- Dashboard renders responsively, tooltips show formatted values with units, and legends are readable in light and dark themes.
- With >5K points, rendering stays smooth (Canvas/downsampling/windowing applied).
- Real-time charts cap retained points and clean up subscriptions on unmount.

<!-- Source: roedyrustam/vibes-plug, skills/data-visualization-expert/SKILL.md, MIT (English core; isometric-anatomy section omitted in text recovery). Text-only recovery via browser 2026-12-11. -->

## Chart Choice Quick Reference
- Trend over time: line or area chart with a clear time axis.
- Category comparison: sorted bar chart, not pie, when values are close.
- Part-to-whole with few slices: pie or treemap with labels and totals.
- Correlation: scatter plot with units on both axes and sample size stated.
- Distribution: histogram or heatmap with bin size documented.
- Ranking: horizontal bar list (Tremor BarList) sorted descending.
- KPI headline: Metric card with period comparison, never a naked number.
- Always show the data window and refresh time on live dashboards.
