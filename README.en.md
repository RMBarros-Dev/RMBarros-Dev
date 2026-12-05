# Renan Monteiro Barros

[Português (Brasil)](README.md) · [Español](README.es.md)

I am a Computer Science undergraduate at Universidade Cruzeiro do Sul. I build academic and experimental software projects focused on **HTTP APIs, data modelling, automated testing, and web applications**. To review my work, start with the [Api-Connect HTTP tests](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/test/app.test.js) or the [Olokuti Digital architecture](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/docs/architecture/README.md).

![Renan Monteiro Barros's portfolio banner](assets/brand/banner.svg)

## Selected projects

Evidence links point to specific commits. To reproduce a case, use the same commit as the linked evidence, without real credentials or data. The commands below show how to verify each project; they do not imply that tests were run during this editorial review.

### Olokuti Digital · academic MVP

- **Problem:** organize a catalogue and operational tasks in a study of sustainable commerce.
- **Decision:** use a modular Django monolith with separate catalogue, accounts, operations, reports, and audit modules. Server-rendered templates and partial updates with HTMX support the workflows without a separate SPA.
- **How to verify:** in a Python 3.12 virtual environment, follow the [setup instructions](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/README.md#08--local-installation) and run `python -m pytest -q`. Start with the [group and permission tests](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/tests/test_roles.py) to inspect the access rules.
- **Limit:** a prototype with no institutional affiliation or commercial integration. The suite uses SQLite; it does not establish how PostgreSQL behaves in production.

### Instituto Nova Esperança · institutional website project

- **Problem:** publish and maintain institutional content in several languages.
- **Decision:** generate HTML pages by locale, share assets, and use Node.js scripts to check consistency across languages. The [architecture](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/6622aa932286bcc4e91666b4ed394531936246b5/docs/architecture/README.md) shows how content, the build, and the PWA cache fit together.
- **How to verify:** using Node.js 22, run `npm run qa`, `npm run test:i18n`, and `npm run build`, as shown in the [CI workflow](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/6622aa932286bcc4e91666b4ed394531936246b5/.github/workflows/ci.yml).
- **Limit:** this is a static site. A passing build does not establish form delivery or full accessibility conformance.

### Api-Connect · API lab

- **Problem:** compare the structure of HTTP services in Node.js/Express and .NET Aspire without assuming identical API contracts.
- **Decision:** keep the implementations independent. The Express track separates routes, validation, controllers, and in-memory state; in .NET, the AppHost coordinates the API and web client. See the [architecture diagrams](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/docs/architecture/README.md).
- **How to verify:** using Node.js 22, run `npm ci` and `npm test`. The [HTTP tests](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/test/app.test.js) start a server on an ephemeral port and exercise behaviours including the create, read, update, and delete lifecycle.
- **Limit:** the Express example uses synthetic in-memory data and has no authentication or authorization. Do not expose it as a production service.

### Jogo da Adivinhação · C# exercise

- **Problem:** practise game rules and input validation without tying all logic to the console.
- **Decision:** separate [guess evaluation and response parsing](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o/RegrasDaPartida.cs) from terminal interaction so the rules can be tested without interactive input.
- **How to verify:** using .NET 10, run `dotnet test "Jogo da Adivinhação.slnx"`. The [xUnit suite](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs) covers boundaries, guess outcomes, and replay responses.
- **Limit:** rule tests do not cover a full interactive game. Handling end-of-input during gameplay is a next step.

Other projects: [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop), a digital store prototype, and [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario), a command-line banking simulation.

## Demonstrated skills

- **HTTP contracts and integration testing:** [Express CRUD lifecycle test](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/test/app.test.js).
- **Modularity and access control:** [Django architecture](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/docs/architecture/README.md) and [permission tests](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/tests/test_roles.py).
- **Internationalization and automated validation:** [QA, locale, and build scripts](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/6622aa932286bcc4e91666b4ed394531936246b5/package.json).
- **Rule isolation and unit testing:** [C# game rules](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o/RegrasDaPartida.cs) and [xUnit test cases](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs).

## Education

- **B.Sc. in Computer Science**, Universidade Cruzeiro do Sul Virtual. In progress.
- **Technical qualification in Administration integrated with secondary education**, ETE Professora Célia Siqueira (Pernambuco, Brazil). Completed in 2022.
- **Continuing education:** [catalogue with providers, course hours, and documentary notes](docs/certifications.en.md). Nominal hours are not professional experience or demonstrated proficiency.

## Contact

[GitHub repositories](https://github.com/RMBarros-Dev?tab=repositories) · [Email](mailto:cienciadacomputacaorenan@gmail.com)

## Code metrics

The chart and figures below use GitHub Linguist classifications across the six portfolio repositories. File-size distribution does not measure proficiency, quality, or effort.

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
