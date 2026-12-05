<!-- RMBarros-Dev | synchronized multilingual profile | 2026-11-29 -->
<p align="right"><a href="README.md">English</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.es.md">Español</a></p>

<div align="center">
  <img src="assets/brand/banner.svg" alt="Renan Monteiro Barros — Software Development" width="100%" />
  <h1>Renan Monteiro Barros</h1>
  <p><strong>Computer Science Undergraduate | Software Development | Software Engineering</strong></p>
  <p><a href="https://github.com/RMBarros-Dev?tab=repositories">GitHub</a> · <a href="mailto:cienciadacomputacaorenan@gmail.com">Email</a></p>
</div>

## 01 · About

I am a Computer Science undergraduate at Universidade Cruzeiro do Sul, Brazil. I develop academic, personal and experimental projects to apply computing fundamentals to software development. My interests span backend engineering, full-stack applications, HTTP APIs, relational databases, software quality, security and accessible web interfaces.

## 02 · Software portfolio

### [Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital)

Academic MVP for studying digital catalogue management and operational workflows in a sustainable-commerce context. The application organizes products, categories, localized descriptions, tasks and operational information.

- **Features:** Authentication, groups and permissions, catalogue search and filters, task assignment and tracking, CSV exports, reports, audit events and user administration.
- **Architecture:** Modular Django monolith with dedicated accounts, catalogue, operations, reports and audit modules; relational persistence and separate environment settings.
- **Engineering focus:** Data modelling, authorization, server-rendered interfaces, automated tests and deployment configuration.
- **Scope and limitations:** Experimental prototype; no official company affiliation, real payments or inventory synchronization.

**Technologies:** Python 3.12 · Django 5.2 · PostgreSQL · Django ORM · HTML · CSS · Bootstrap · HTMX · JavaScript · Gunicorn · WhiteNoise · pytest · Ruff · Railway

[Source code](https://github.com/RMBarros-Dev/Olokuti-Digital) · [Configured demonstration (availability may vary)](https://olokuti-web-production.up.railway.app/)

### [Instituto Nova Esperança](https://github.com/RMBarros-Dev/instituto-nova-esperanca)

Multilingual institutional website designed to organize public-facing content, projects, communication and information about participation and transparency.

- **Features:** Institutional pages, localized content, navigation, accessibility preferences, responsive layouts and PWA resources.
- **Architecture:** Static multi-page architecture with shared styles, JavaScript modules, JSON content, locale directories and Node.js build and validation scripts.
- **Engineering focus:** Internationalization, content organization, web accessibility, PWA development and automated link, route and content checks.
- **Scope and limitations:** Automated accessibility checks do not establish WCAG conformance; no business backend or database is claimed.

**Technologies:** HTML5 · CSS3 · JavaScript · JSON · Node.js · npm · PWA · Web App Manifest · Service Worker · GitHub Actions · CodeQL

[Source code](https://github.com/RMBarros-Dev/instituto-nova-esperanca)

### [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop)

Full-stack study of a digital game storefront, integrating a web interface with a backend service and relational persistence.

- **Features:** Game catalogue, game detail pages, library view, shopping cart and demonstrative checkout endpoint.
- **Architecture:** React frontend consumes ASP.NET Core HTTP endpoints; EF Core accesses SQL Server LocalDB; Aspire AppHost coordinates local components.
- **Engineering focus:** Frontend/backend integration, typed interfaces, API design, state management, relational persistence and local orchestration.
- **Scope and limitations:** Educational storefront; checkout does not process real payments.

**Technologies:** C# · .NET 10 · ASP.NET Core · React 19 · TypeScript · Vite · Tailwind CSS · Entity Framework Core · SQL Server LocalDB · .NET Aspire

[Source code](https://github.com/RMBarros-Dev/Hydra-Digital-Shop)

### [Api-Connect](https://github.com/RMBarros-Dev/Api-Connect)

Comparative backend laboratory for studying HTTP APIs through two independent implementations, Node.js/Express and .NET.

- **Features:** Express user CRUD routes and .NET example endpoints, with a Blazor client and development OpenAPI documentation.
- **Architecture:** Express separates routes, controllers and in-memory data; the .NET track uses ApiService, AppHost, ServiceDefaults and Blazor Web.
- **Engineering focus:** HTTP methods, JSON contracts, request handling, backend modularity and comparison of runtime ecosystems.
- **Scope and limitations:** Express storage is volatile and lacks authentication and authorization; not a production API.

**Technologies:** JavaScript · Node.js · Express · C# · .NET 10 · ASP.NET Core · Blazor · .NET Aspire · OpenAPI · GitHub Actions

[Source code](https://github.com/RMBarros-Dev/Api-Connect)

### [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario)

Educational console simulation of selected banking-domain operations, focused on business logic and object-oriented design.

- **Features:** Credit, debit, transfers, checking and savings accounts, demonstrative card flows, transaction history and local persistence.
- **Architecture:** Domain models, account and card services, repository interfaces, file-based and in-memory repositories, separate console interaction and xUnit tests.
- **Engineering focus:** Encapsulation, business rules, monetary precision, persistence abstractions, localization and unit testing.
- **Scope and limitations:** Simulation only; not a financial service or real banking system.

**Technologies:** C# · .NET 10 · xUnit · Git · GitHub Actions · CodeQL

[Source code](https://github.com/RMBarros-Dev/Sistema-Bancario)

### [Jogo da Adivinhação](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o)

Console game for practicing programming fundamentals and testable game logic.

- **Features:** Secret number from 1 to 100, five valid attempts, higher/lower hints, invalid input handling and replay.
- **Architecture:** Dedicated Partida class separates game rules from console interaction; an injectable Random enables deterministic tests in a separate test project.
- **Engineering focus:** Algorithms, loops, conditionals, encapsulation, boundary validation and deterministic testing.
- **Scope and limitations:** Local educational exercise without networking, accounts or persistence.

**Technologies:** C# · .NET 10 · Git · GitHub Actions · CodeQL

[Source code](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o)

> Projects are academic or experimental. Features and technologies are described from repository documentation; tests, deployments and production readiness must be verified independently.

## 03 · Technologies and tools

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white" alt="C#" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git" />
</p>

| Technical scope | Technologies |
|---|---|
| Backend | Python · Django · C# · .NET · ASP.NET Core · Node.js · Express |
| Frontend | HTML · CSS · JavaScript · TypeScript · React · HTMX · Blazor |
| Data and persistence | SQL · PostgreSQL · SQL Server LocalDB · Django ORM · Entity Framework Core |
| Web and delivery | PWA · Service Worker · .NET Aspire · Railway |
| Quality and tooling | Git · GitHub · GitHub Actions · pytest · xUnit · Ruff · CodeQL |

## 04 · Engineering practices

- Modular organization, separation of responsibilities and architecture proportional to the problem.
- Data modelling, input validation and access control where applicable.
- Version control, reproducible setup, automated tests and continuous integration.
- Responsive interfaces, localization, accessibility and documentation of limitations.

## 05 · Education and continuing learning

### Formal education

| Programme | Institution | Status |
|---|---|---|
| B.Sc. in Computer Science | Universidade Cruzeiro do Sul Virtual | In progress; completing the third semester as reported in November 2026 |
| Technical qualification in Administration integrated with secondary education | ETE Professora Célia Siqueira, Pernambuco, Brazil | Completed in 2022 |

Academic interests: algorithms, data structures, programming, software engineering, databases, networking, cybersecurity, data science and artificial intelligence. The technical qualification complements computing studies with a business and administrative perspective; no professional experience is implied.

### Continuing education

**45 documented education records · 2,136 nominal hours**

| Institution | Records | Nominal hours |
|---|---:|---:|
| Universidade Cruzeiro do Sul / Virtual | 14 | 1,520 h |
| FGV Online | 17 | 222 h |
| Cisco Networking Academy / UNICSUL / SENAI-SC–LAB365 | 8 | 220 h |
| Enap | 6 | 174 h |
| **Total** | **45** | **2,136 h** |

| Knowledge area | Records | Nominal hours |
|---|---:|---:|
| Software development and engineering | 8 | 340 h |
| Infrastructure, networking and cloud | 5 | 514 h |
| Cybersecurity, forensics and IT governance | 10 | 470 h |
| Data, data science and AI | 10 | 338 h |
| Management, business and digital transformation | 4 | 257 h |
| UX, design and interactive applications | 7 | 204 h |
| Digital research and information literacy | 1 | 13 h |
| **Total** | **45** | **2,136 h** |

<details>
<summary>Study areas and course topics</summary>

**Software development and engineering — 340 h**

Advanced Programming, Agile Software Development, Python Essentials 1, Git and GitHub, HTML/CSS, R, Scrum, Kanban.

**Infrastructure, networking and cloud — 514 h**

Network and Server Administration, Cisco Networks, Cloud Computing Architectures, Networking Devices, Networking Basics.

**Cybersecurity, forensics and IT governance — 470 h**

Secure Coding, COBIT/ITIL, Computer Forensics, Cyber Threat Management, Data Protection, Cybersecurity, Digital Security Awareness, Ethical Hacker, Endpoint Security, Network Defense.

**Data, data science and AI — 338 h**

Data Storage and Management, Data Science, SQL, Responsible Data Innovation, Machine Learning, AI and Digital Transformation, Linear Algebra, Prompt Engineering, Big Data, Predictive Solutions with R and Python.

**Management, business and digital transformation — 257 h**

Business Knowledge, Municipal Management, New Technologies for Digital Transformation, General Principles of Auditing.

**UX, design and interactive applications — 204 h**

Digital Animation, Visual and Graphic Planning, Design Thinking, Mobile Games, Instructional Design with Articulate Storyline 360, LaTeX, UX.

**Digital research and information literacy — 13 h**

Digital Research Mechanisms in Digital Environments.

</details>

The Cisco Junior Cybersecurity Analyst Career Path (120 h) was completed on 21 November 2026. Its workload is not added separately to the total because constituent courses are already counted. The catalogue distinguishes certificates, participation statements and learning tracks; nominal hours are not net study time, experience or proof of proficiency.

[Complete catalogue with course-level workloads, dates and documentary notes](docs/certifications.en.md) · [Portuguese catalogue](docs/certifications.md)

## 06 · Development roadmap

- Strengthen algorithms, data structures and software design.
- Improve API contracts, database modelling and automated testing.
- Validate deployments, accessibility, security and operational reliability.
- Document technical decisions and build reproducible projects.

## 07 · Contact

- GitHub: [RMBarros-Dev](https://github.com/RMBarros-Dev)
- Email: [cienciadacomputacaorenan@gmail.com](mailto:cienciadacomputacaorenan@gmail.com)

---

<sub>RMBarros-Dev · Computer Science · Software Development</sub>

<!-- REPOSITORY_METRICS_START -->
### Portfolio language distribution

Metrics pending first scheduled refresh.
<!-- REPOSITORY_METRICS_END -->
