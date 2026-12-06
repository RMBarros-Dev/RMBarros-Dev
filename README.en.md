# Renan Monteiro Barros

**Computer Science undergraduate · Software development**

[Português (Brasil)](README.md) · [Español](README.es.md) · [Email](mailto:cienciadacomputacaorenan@gmail.com)

![Copper and ivory RM monogram on deep green](assets/brand/banner.svg)

[About me](#about-me) · [Formal education](#formal-education) · [Courses and certificates](#courses-and-certificates) · [Languages and tools](#languages-and-tools) · [Selected projects](#selected-projects) · [Community, security, and license](#community-security-and-license)

## About me

I study Computer Science at Universidade Cruzeiro do Sul Virtual and completed a technical qualification in Administration. That background helps me look at software from the user’s side: what information needs to be reliable, where a process can fail, and what would make the work easier.

My focus is **backend development, HTTP APIs, relational databases, and automated testing**. I also build web interfaces to see how the whole system works, from data entry to the response on screen. I turn problem rules into code that can be tested, documented, and reviewed.

- **Backend and data:** Structure routes, validation, and business rules; model data and separate persistence from application logic.
- **Software quality:** Write unit, integration, and browser tests; use GitHub Actions to verify changes.
- **Interfaces and documentation:** Build web interfaces, document setup, and explain what a prototype does not cover.

<a name="education"></a>

## Formal education

- **B.Sc. in Computer Science** · Universidade Cruzeiro do Sul Virtual · **In progress**. Interests include algorithms, data structures, software engineering, and databases.
- **Technical qualification in Administration integrated with secondary education** · ETE Professora Célia Siqueira, Pernambuco, Brazil · **Completed in 2022**. Training in processes, organisation, and management complements my computing studies.

## Courses and certificates

The [complete catalogue](docs/certifications.en.md) lists **45 training records and 2,136 stated hours**. These are nominal course workloads, not net study time or a measure of proficiency.

| Institution or issuer group | Records | Hours | Documented examples |
|---|---:|---:|---|
| Universidade Cruzeiro do Sul / Virtual | 14 | 1,520 h | Advanced Programming (140 h), Agile Software Development (120 h), Data Storage and Management (160 h), and Cloud Computing Architectures (110 h). |
| FGV Online | 17 | 222 h | Introduction to Data Science (60 h), SQL (24 h), Git and GitHub (15 h), and web development with CSS and HTML (15 h). |
| Cisco Networking Academy / UNICSUL and SENAI-SC/LAB365 | 8 | 220 h | Python Essentials 1 (30 h), Networking Basics (22 h), Endpoint Security (27 h), and Network Defense (27 h). |
| Enap | 6 | 174 h | Predictive Solutions with R and Python (25 h), AI and Digital Transformation (15 h), and Big Data for Decision-Making (25 h). |

**Cisco Junior Cybersecurity Analyst learning path:** completed in 2026 with a documented workload of 120 h. The path is not added separately because its courses already appear in the catalogue.

## Languages and tools

Languages used in portfolio code are distinct from those studied in courses. Markup, frameworks, and engineering tools are identified separately.

- **Python:** Django access rules, catalogue and operations modules, and pytest tests in Olokuti Digital.
- **C#:** ASP.NET Core and .NET in Hydra and Api-Connect; an educational banking simulation and game rules tested with xUnit.
- **JavaScript:** Node.js/Express HTTP APIs in Api-Connect; web behaviour and validation scripts in Instituto.
- **TypeScript:** React components and UI state in Hydra Digital Shop.
- **SQL:** Relational modelling and persistence with PostgreSQL and SQL Server LocalDB in the respective projects; additional SQL training at FGV.
- **HTML and CSS · markup and styling:** Responsive pages, templates, and shared resources in web projects.
- **R · coursework:** Introductory R programming and automation at FGV and predictive solutions with R and Python at Enap. Not presented as production experience.
- **Engineering tools:** Git and GitHub, GitHub Actions, pytest, xUnit, Chromium/Playwright, and CodeQL, depending on the project.

## Selected projects

These are academic or experimental projects. Evidence links point to specific commits so the implementation is easy to review.

### [Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital) · Academic catalogue and operations MVP

- **Goal:** Practise organising products and tracking tasks in one system.
- **Implementation:** A modular Django monolith for catalogue, accounts, operations, reports, and audit. It uses group-based access and server-rendered templates with HTMX.
- **Evidence:** [Architecture](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/c0b69b994d71a709f49f6a71faf1568b5cefa298/docs/architecture/README.md) · [Permission tests](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/c0b69b994d71a709f49f6a71faf1568b5cefa298/tests/test_roles.py)
- **Limit:** A prototype without commercial integration or institutional affiliation.

### [Api-Connect](https://github.com/RMBarros-Dev/Api-Connect) · HTTP API lab

- **Goal:** Compare how HTTP services are organised in two ecosystems.
- **Implementation:** Independent Node.js/Express and .NET Aspire implementations. The Express track separates routes, validation, and controllers; integration tests cover the CRUD cycle.
- **Evidence:** [CRUD integration test](https://github.com/RMBarros-Dev/Api-Connect/blob/5dddbb0b359a07e0c2189e344f3a78f4e9918776/test/app.test.js)
- **Limit:** The Express example uses volatile data and is not a production API.

### [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop) · Experimental digital storefront

- **Goal:** Integrate catalogue, library, and cart in one full-stack project.
- **Implementation:** React and TypeScript for the interface, ASP.NET Core for the API, and EF Core with SQL Server LocalDB. .NET Aspire coordinates local components.
- **Evidence:** [Browser navigation regression](https://github.com/RMBarros-Dev/Hydra-Digital-Shop/blob/953fcf1f91b305824bbbafb46309502a077b1754/frontend/tests/router-regression.mjs)
- **Limit:** The checkout is a demo and does not move real money.

### [Instituto Nova Esperança](https://github.com/RMBarros-Dev/instituto-nova-esperanca) · Multilingual institutional website

- **Goal:** Organise content by language without duplicating all interface resources.
- **Implementation:** Localised static pages, JSON content, PWA assets, and Node.js scripts to validate translations and builds.
- **Evidence:** [QA, language, and build scripts](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/13b655f9efb75d1969d03ae4602ca2719fdb3c6d/package.json)
- **Limit:** Automated checks do not certify full accessibility compliance.

### [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario) · Command-line banking simulation

- **Goal:** Practise business rules and separate domain logic from persistence.
- **Implementation:** C# simulation of credits, debits, and transfers with services, file or in-memory repositories, xUnit tests, and decimal arithmetic for money.
- **Evidence:** [Build and test workflow](https://github.com/RMBarros-Dev/Sistema-Bancario/blob/2d753dbe9ba9fd12efe92bc0a3734b6ba1fe6acb/.github/workflows/dotnet.yml)
- **Limit:** An educational exercise, not a financial service.

### [Jogo da Adivinhação](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o) · C# console game

- **Goal:** Separate game rules, input validation, and interaction with the terminal.
- **Implementation:** Guess evaluation and replay input are tested separately. Tests can control the source of randomness.
- **Evidence:** [xUnit tests for game rules](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/bbcd295cdc3277420c52d54403f20a92aae3855d/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs)
- **Limit:** A local application without networking, accounts, or persistence.

[All repositories](https://github.com/RMBarros-Dev?tab=repositories)

## Community, security, and license

[Code of conduct](CODE_OF_CONDUCT.md) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE) · [Security reports](SECURITY.md)

This repository contains the profile and portfolio. Each linked project has its own documentation and license. Use the private reporting channels in the relevant policy for security or conduct concerns.

## Code metrics

File-size distribution across portfolio repositories, according to GitHub Linguist. It does not score proficiency, quality, or effort.

<!-- REPOSITORY_METRICS_START -->
### Portfolio language distribution (GitHub Linguist)

![Repository language distribution](assets/metrics/repository-languages.svg)

| Language | Source bytes | Share |
|---|---:|---:|
| HTML | 1,576,874 | 62.42% |
| JavaScript | 604,212 | 23.92% |
| CSS | 133,586 | 5.29% |
| Python | 109,893 | 4.35% |
| C# | 63,451 | 2.51% |
| TypeScript | 27,548 | 1.09% |
| PowerShell | 10,527 | 0.42% |
| Procfile | 97 | 0.00% |

_Total measured source bytes: 2,526,188._

<!-- REPOSITORY_METRICS_END -->
