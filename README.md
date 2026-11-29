<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Atharv Patil. Software, Data and AI Engineering." width="100%">
</picture>

I build software, data and AI projects that solve real business problems. Each project is tested, explains how it works, and is open about its limits.

**Portfolio website: [atharv1414.github.io](https://atharv1414.github.io/)**. Case studies, a daily build log and a searchable list of every project.

[![tests](https://github.com/Atharv1414/daily-projects/actions/workflows/tests.yml/badge.svg)](https://github.com/Atharv1414/daily-projects/actions/workflows/tests.yml)

## Featured projects

### Open-source tools

| Project | What it does | Built with |
|---|---|---|
| [**rowdelta**](https://github.com/Atharv1414/rowdelta) | Shows exactly what changed between two versions of a table: added, removed and changed rows, and the old and new value of each changed column. Works on CSV, Parquet, JSON, SQLite or a file at a git revision, compares 10 million rows in about 7 seconds on a laptop, and comes with a GitHub Action for pull requests. | Python, DuckDB, SQL, GitHub Actions |

### Websites and apps

| Project | What it does | Built with |
|---|---|---|
| [**Withyreach Hotel**](https://github.com/Atharv1414/withyreach-hotel)<br>[See it live](https://atharv1414.github.io/withyreach-hotel/) | A website for a made-up hotel. Its colours change through the day to match the real position of the sun. | React, JavaScript, SCSS |
| [**Lantern Hall**](https://github.com/Atharv1414/lantern-hall)<br>[See it live](https://atharv1414.github.io/lantern-hall/) | A theatre booking site. Visitors pick their seats, and no seat can be sold twice, even when many people book at once. | React, FastAPI, MongoDB |
| [**Workout Buddy**](https://github.com/Atharv1414/workout_buddy) | A phone app that counts your exercise reps and scores your form. Video stays on the phone. | Flutter, Dart, ML Kit |

### AI

| Project | What it does | Built with |
|---|---|---|
| [**Open Desk**](https://github.com/Atharv1414/ai-support-desk)<br>[See it live](https://atharv1414.github.io/ai-support-desk/) | An AI helper for customer support. It finds answers, shows where they came from, and asks a person before giving a refund. | React, Python, MySQL, RAG, LoRA |
| [**Azure Handbook RAG**](https://github.com/Atharv1414/azure-handbook-rag) | Answers questions about company documents and links each answer to its source. Built and tested, not yet run on live Azure. | Python, Azure AI Search, Azure AI Foundry |
| [**Broadband Support Agent**](https://github.com/Atharv1414/daily-projects/tree/main/broadband-support-agent) | An AI agent for a broadband company. It follows set rules and needs a person's approval for important actions. | Python, Claude, Pydantic |
| [**Traffic Light Optimisation**](https://github.com/Atharv1414/traffic-light-optimisation) | Counts cars on camera and adjusts the green lights. In simulation it cut delays by 12% to 93%. | Python, YOLOv8, OpenCV |

### Data analysis

| Project | What it does | Built with |
|---|---|---|
| [**NYC Congestion Pricing**](https://github.com/Atharv1414/nyc-congestion-pricing-impact) | Checks whether New York's new road charge made traffic faster, using 128 million real taxi trips. Compared with other parts of Manhattan, taxis in the zone were about 3.1% faster in 2025, but most of the gain had faded by the end of the year. | Python, SQL, DuckDB |
| [**A/B Test Study**](https://github.com/Atharv1414/ab-test-meta-analysis) | Studies 32,487 real A/B tests. Winners looked 61% better in their own test but were only 27% better when checked again. | Python, statistics |
| [**Retail Customer Value**](https://github.com/Atharv1414/retail-customer-value) | Predicts which customers will spend the most. The top-rated 20% made up 76% of these customers' spending over the next six months. | SQL, dbt, Python |

### Data and software engineering

| Project | What it does | Built with |
|---|---|---|
| [**Web Scraping Pipeline**](https://github.com/Atharv1414/daily-projects/tree/main/web-scraping-pipeline) | Collects data from websites, checks it and stores it. It keeps going when a page fails. A live run loaded 1,100 records in 52 seconds. | Python, MySQL |
| [**Warehouse Stock API**](https://github.com/Atharv1414/warehouse-stock-reservation-api) | Reserves stock when many orders arrive together. A test with 3,000 reservations never sold more than was in stock. | C#, ASP.NET Core |
| [**Factory Data Store**](https://github.com/Atharv1414/factory-telemetry-historian) | Stores readings from factory machines in about one sixth of the space, and recovers safely after a crash. | C++ |

The New York, A/B test and retail projects use real public data. Other projects use made-up data unless they say otherwise.

## Screenshots

| [Withyreach Hotel](https://atharv1414.github.io/withyreach-hotel/) | [Lantern Hall](https://atharv1414.github.io/lantern-hall/) |
|---|---|
| [<img src="https://raw.githubusercontent.com/Atharv1414/withyreach-hotel/main/docs/home-dusk.png" alt="Hotel home page at dusk over a reedbed" width="400">](https://atharv1414.github.io/withyreach-hotel/) | [<img src="https://raw.githubusercontent.com/Atharv1414/lantern-hall/main/docs/seats.png" alt="Theatre seat map with three seats chosen" width="400">](https://atharv1414.github.io/lantern-hall/) |
| Click the picture to open the website | Click the picture to open the demo website |

**Traffic Light Optimisation:** both sides have the same simulated traffic. The left side uses fixed timings. The right side counts the cars and changes the lights to suit.

[![Two simulated junctions side by side. The adaptive one serves more vehicles and has a shorter queue.](https://raw.githubusercontent.com/Atharv1414/traffic-light-optimisation/main/docs/demo.gif)](https://github.com/Atharv1414/traffic-light-optimisation)

| [Grocery Sales Dashboard](https://github.com/Atharv1414/daily-projects/tree/main/grocery-retail-bi-mart) | [Marketing Results](https://github.com/Atharv1414/daily-projects/tree/main/ecommerce-marketing-attribution) |
|---|---|
| <img src="https://raw.githubusercontent.com/Atharv1414/daily-projects/main/grocery-retail-bi-mart/docs/images/dashboard.png" alt="Trading dashboard with KPI cards and monthly sales against target" width="400"> | <img src="https://raw.githubusercontent.com/Atharv1414/daily-projects/main/ecommerce-marketing-attribution/docs/charts/roas_by_model.png" alt="Bar chart showing that return on ad spend by channel depends on the attribution model" width="400"> |
| A sales dashboard where each person sees only the data they are allowed to | Compares six ways to work out which adverts led to sales |

## Latest projects

<!-- latest:start -->
| Added | Project | Role | Built with |
|---|---|---|---|
| 29 Nov 2026 | [Property Listings Entity Resolution](https://github.com/Atharv1414/daily-projects/tree/main/property-listings-entity-resolution) | Data Engineer | Python, DuckDB, multi-format portal feeds |
| 29 Nov 2026 | [Charity Donations & Gift Aid Database](https://github.com/Atharv1414/daily-projects/tree/main/charity-gift-aid-database) | Software Engineer | SQL / PostgreSQL 17, forced row-level security |
| 29 Nov 2026 | [UK Payroll Engine](https://github.com/Atharv1414/daily-projects/tree/main/uk-payroll-engine) | Software Engineer | C# / .NET 10, ASP.NET Core minimal APIs, EF Core + SQLite |
| 28 Nov 2026 | [Launch Forecast & Business Case](https://github.com/Atharv1414/daily-projects/tree/main/launch-forecast-business-case) | Business Analyst | Python, NumPy, Excel model with live formulas |
| 28 Nov 2026 | [UK & Ireland Commercial Performance Pack](https://github.com/Atharv1414/daily-projects/tree/main/commercial-performance-pack) | Business Analyst | Python, pandas, Excel |
| 28 Nov 2026 | [NHS Epilepsy Prescribing Market Insights](https://github.com/Atharv1414/daily-projects/tree/main/nhs-epilepsy-market-insights) | Business Analyst | Python, SQL, pandas |

33 projects so far, covering 9 roles.
<!-- latest:end -->

See all of them in [**daily-projects**](https://github.com/Atharv1414/daily-projects).

## More projects by role

- **Software engineer:** [Candid Blog](https://github.com/Atharv1414/daily-projects/tree/main/candid-blog) · [Expense Tracker](https://github.com/Atharv1414/daily-projects/tree/main/expense-tracker-cli) · [French Lingo](https://github.com/Atharv1414/daily-projects/tree/main/french-lingo)
- **AI engineer:** [Hotel Revenue SQL Agent](https://github.com/Atharv1414/daily-projects/tree/main/hotel-revenue-sql-agent)
- **Data engineer:** [Smart Meter Lakehouse](https://github.com/Atharv1414/daily-projects/tree/main/smart-meter-lakehouse) · [Streaming Quality Pipeline](https://github.com/Atharv1414/daily-projects/tree/main/streaming-qoe-pipeline)
- **Data analyst:** [NHS Missed Appointments](https://github.com/Atharv1414/daily-projects/tree/main/nhs-outpatient-dna-analysis) · [Marketing Results](https://github.com/Atharv1414/daily-projects/tree/main/ecommerce-marketing-attribution)
- **BI developer:** [Grocery Sales Dashboard](https://github.com/Atharv1414/daily-projects/tree/main/grocery-retail-bi-mart) · [Law Firm Profitability](https://github.com/Atharv1414/daily-projects/tree/main/law-firm-profitability-bi)
- **Business analyst:** [Motor Claims Business Case](https://github.com/Atharv1414/daily-projects/tree/main/motor-claims-fnol-business-case) · [Damp and Mould Repairs](https://github.com/Atharv1414/daily-projects/tree/main/damp-mould-repairs-business-case)

## Skills

- **Languages:** Python · SQL · JavaScript · HTML · SCSS · C# · C++ · Dart
- **Websites:** React · Vite · Flask · FastAPI · ASP.NET Core
- **Mobile:** Flutter
- **Data:** pandas · NumPy · dbt · DuckDB · PostgreSQL · MySQL · MongoDB · SQLite · Plotly
- **AI:** AI agents · RAG · LLM fine-tuning · MLOps · scikit-learn · PyTorch · YOLOv8 · Claude · Azure AI Search
- **Testing and delivery:** pytest · Vitest · Playwright · Docker · GitHub Actions
- **Ways of working:** AI-assisted development with Claude Code
