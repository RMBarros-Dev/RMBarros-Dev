<!-- RMBarros-Dev | synchronized multilingual profile | 2026-11-29 -->
<p align="right"><a href="README.md">English</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.es.md">Español</a></p>

<div align="center">
  <img src="assets/brand/banner.svg" alt="Renan Monteiro Barros — Software Development" width="100%" />
  <h1>Renan Monteiro Barros</h1>
  <p><strong>Estudante de Ciência da Computação | Desenvolvimento de Software | Engenharia de Software</strong></p>
  <p><a href="https://github.com/RMBarros-Dev?tab=repositories">GitHub</a> · <a href="mailto:cienciadacomputacaorenan@gmail.com">Email</a></p>
</div>

## 01 · Sobre mim

Sou estudante de bacharelado em Ciência da Computação na Universidade Cruzeiro do Sul. Desenvolvo projetos acadêmicos, pessoais e experimentais para aplicar fundamentos da computação ao desenvolvimento de software. Meus interesses abrangem engenharia backend, aplicações Full Stack, APIs HTTP, bancos de dados relacionais, qualidade de software, segurança e interfaces web acessíveis.

## 02 · Portfólio de software

### [Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital)

MVP acadêmico para estudar a digitalização de catálogos e fluxos operacionais no contexto do comércio sustentável. Organiza produtos, categorias, descrições localizadas, tarefas e informações operacionais.

- **Funcionalidades:** Autenticação, grupos e permissões, busca e filtros de catálogo, atribuição e acompanhamento de tarefas, exportação CSV, relatórios, auditoria e administração de usuários.
- **Arquitetura:** Monólito modular Django com módulos de contas, catálogo, operações, relatórios e auditoria; persistência relacional e configurações por ambiente.
- **Foco de engenharia:** Modelagem de dados, autorização, interfaces renderizadas no servidor, testes automatizados e configuração de implantação.
- **Escopo e limitações:** Protótipo experimental, sem vínculo oficial com a empresa, pagamentos reais ou sincronização de estoque.

**Tecnologias:** Python 3.12 · Django 5.2 · PostgreSQL · Django ORM · HTML · CSS · Bootstrap · HTMX · JavaScript · Gunicorn · WhiteNoise · pytest · Ruff · Railway

[Código-fonte](https://github.com/RMBarros-Dev/Olokuti-Digital) · [Demonstração configurada (disponibilidade variável)](https://olokuti-web-production.up.railway.app/)

### [Instituto Nova Esperança](https://github.com/RMBarros-Dev/instituto-nova-esperanca)

Website institucional multilíngue destinado a organizar conteúdo público, projetos, comunicação e informações sobre participação e transparência.

- **Funcionalidades:** Páginas institucionais, conteúdo localizado, navegação, preferências de acessibilidade, layouts responsivos e recursos PWA.
- **Arquitetura:** Arquitetura estática multipágina com estilos compartilhados, módulos JavaScript, conteúdo JSON, diretórios por idioma e scripts Node.js de build e validação.
- **Foco de engenharia:** Internacionalização, organização de conteúdo, acessibilidade web, desenvolvimento PWA e verificações automatizadas de links, rotas e conteúdo.
- **Escopo e limitações:** Verificações automatizadas não certificam conformidade WCAG; não se afirma a existência de backend de negócio ou banco de dados.

**Tecnologias:** HTML5 · CSS3 · JavaScript · JSON · Node.js · npm · PWA · Web App Manifest · Service Worker · GitHub Actions · CodeQL

[Código-fonte](https://github.com/RMBarros-Dev/instituto-nova-esperanca)

### [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop)

Estudo Full Stack de uma loja digital de jogos, integrando interface web, serviço backend e persistência relacional.

- **Funcionalidades:** Catálogo de jogos, páginas de detalhes, biblioteca, carrinho e endpoint demonstrativo de checkout.
- **Arquitetura:** Frontend React consome endpoints HTTP do ASP.NET Core; EF Core acessa SQL Server LocalDB; Aspire AppHost coordena os componentes locais.
- **Foco de engenharia:** Integração frontend/backend, interfaces tipadas, design de APIs, gestão de estado, persistência relacional e orquestração local.
- **Escopo e limitações:** Loja educacional; o checkout não processa pagamentos reais.

**Tecnologias:** C# · .NET 10 · ASP.NET Core · React 19 · TypeScript · Vite · Tailwind CSS · Entity Framework Core · SQL Server LocalDB · .NET Aspire

[Código-fonte](https://github.com/RMBarros-Dev/Hydra-Digital-Shop)

### [Api-Connect](https://github.com/RMBarros-Dev/Api-Connect)

Laboratório comparativo de backend para estudar APIs HTTP em duas implementações independentes, Node.js/Express e .NET.

- **Funcionalidades:** Rotas CRUD de usuários no Express e endpoints demonstrativos em .NET, com cliente Blazor e documentação OpenAPI no ambiente de desenvolvimento.
- **Arquitetura:** Express separa rotas, controladores e dados em memória; a frente .NET utiliza ApiService, AppHost, ServiceDefaults e Blazor Web.
- **Foco de engenharia:** Métodos HTTP, contratos JSON, tratamento de requisições, modularidade backend e comparação de ecossistemas.
- **Escopo e limitações:** O armazenamento Express é volátil e não possui autenticação ou autorização; não é uma API de produção.

**Tecnologias:** JavaScript · Node.js · Express · C# · .NET 10 · ASP.NET Core · Blazor · .NET Aspire · OpenAPI · GitHub Actions

[Código-fonte](https://github.com/RMBarros-Dev/Api-Connect)

### [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario)

Simulação educacional de operações bancárias em console, voltada à lógica de negócio e ao design orientado a objetos.

- **Funcionalidades:** Crédito, débito, transferências, contas corrente e poupança, fluxos demonstrativos de cartões, histórico de transações e persistência local.
- **Arquitetura:** Modelos de domínio, serviços de contas e cartões, interfaces de repositório, persistência em arquivos ou memória, interação de console separada e testes xUnit.
- **Foco de engenharia:** Encapsulamento, regras de negócio, precisão monetária, abstrações de persistência, localização e testes unitários.
- **Escopo e limitações:** Apenas simulação; não é serviço financeiro ou sistema bancário real.

**Tecnologias:** C# · .NET 10 · xUnit · Git · GitHub Actions · CodeQL

[Código-fonte](https://github.com/RMBarros-Dev/Sistema-Bancario)

### [Jogo da Adivinhação](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o)

Jogo de console para praticar fundamentos de programação e lógica testável.

- **Funcionalidades:** Número secreto de 1 a 100, cinco tentativas válidas, dicas de maior ou menor, tratamento de entradas inválidas e reinício de partidas.
- **Arquitetura:** Classe Partida separa as regras da interação de console; Random injetável permite testes determinísticos em projeto de testes separado.
- **Foco de engenharia:** Algoritmos, laços, condições, encapsulamento, validação de limites e testes determinísticos.
- **Escopo e limitações:** Exercício educacional local, sem rede, contas ou persistência.

**Tecnologias:** C# · .NET 10 · Git · GitHub Actions · CodeQL

[Código-fonte](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o)

> Os projetos têm natureza acadêmica ou experimental. Funcionalidades e tecnologias são descritas com base na documentação dos repositórios; testes, implantações e prontidão para produção exigem verificação independente.

## 03 · Tecnologias e ferramentas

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

| Escopo técnico | Tecnologias |
|---|---|
| Backend | Python · Django · C# · .NET · ASP.NET Core · Node.js · Express |
| Frontend | HTML · CSS · JavaScript · TypeScript · React · HTMX · Blazor |
| Dados e persistência | SQL · PostgreSQL · SQL Server LocalDB · Django ORM · Entity Framework Core |
| Web e implantação | PWA · Service Worker · .NET Aspire · Railway |
| Qualidade e ferramentas | Git · GitHub · GitHub Actions · pytest · xUnit · Ruff · CodeQL |

## 04 · Práticas de engenharia

- Organização modular, separação de responsabilidades e arquitetura proporcional ao problema.
- Modelagem de dados, validação de entradas e controle de acesso quando aplicável.
- Controle de versão, configuração reproduzível, testes automatizados e integração contínua.
- Interfaces responsivas, localização, acessibilidade e documentação de limitações.

## 05 · Formação acadêmica e complementar

### Formação acadêmica formal

| Formação | Instituição | Situação |
|---|---|---|
| Bacharelado em Ciência da Computação | Universidade Cruzeiro do Sul Virtual | Em andamento; finalizando o 3º período conforme informado em novembro de 2026 |
| Técnico em Administração integrado ao Ensino Médio | ETE Professora Célia Siqueira, Pernambuco | Concluído em 2022 |

Interesses acadêmicos: algoritmos, estruturas de dados, programação, engenharia de software, bancos de dados, redes, cibersegurança, ciência de dados e inteligência artificial. A formação técnica complementa os estudos de computação com uma perspectiva administrativa e de negócios, sem implicar experiência profissional.

### Formação complementar

**45 registros educacionais documentados · 2.136 horas nominais**

| Instituição | Registros | Horas nominais |
|---|---:|---:|
| Universidade Cruzeiro do Sul / Virtual | 14 | 1.520 h |
| FGV Online | 17 | 222 h |
| Cisco Networking Academy / UNICSUL / SENAI-SC–LAB365 | 8 | 220 h |
| Enap | 6 | 174 h |
| **Total** | **45** | **2.136 h** |

| Área de conhecimento | Registros | Horas nominais |
|---|---:|---:|
| Desenvolvimento e engenharia de software | 8 | 340 h |
| Infraestrutura, redes e nuvem | 5 | 514 h |
| Cibersegurança, perícia e governança de TI | 10 | 470 h |
| Dados, ciência de dados e IA | 10 | 338 h |
| Gestão, negócios e transformação digital | 4 | 257 h |
| UX, design e aplicações interativas | 7 | 204 h |
| Pesquisa digital e competência informacional | 1 | 13 h |
| **Total** | **45** | **2.136 h** |

<details>
<summary>Áreas de estudo e temas dos cursos</summary>

**Desenvolvimento e engenharia de software — 340 h**

Programação Avançada, Desenvolvimento Ágil de Software, Python Essentials 1, Git e GitHub, HTML/CSS, R, Scrum, Kanban.

**Infraestrutura, redes e nuvem — 514 h**

Administração de Redes e Servidores, Redes Cisco, Arquiteturas de Computação em Nuvem, Dispositivos de Rede, Conceitos Básicos de Redes.

**Cibersegurança, perícia e governança de TI — 470 h**

Codificação Segura, COBIT/ITIL, Perícia Forense Computacional, Gerenciamento de Ameaças Cibernéticas, Proteção de Dados, Cibersegurança, Sensibilização para Segurança Digital, Hacker Ético, Segurança de endpoint, Defesa de Redes.

**Dados, ciência de dados e IA — 338 h**

Armazenamento e Gestão de Dados, Ciência de Dados, SQL, Inovação Responsável com Dados, Machine Learning, IA e Transformação Digital, Álgebra Linear, Engenharia de Prompts, Big Data, Soluções Preditivas com R e Python.

**Gestão, negócios e transformação digital — 257 h**

Conhecimento de Negócio, Gestão Municipal, Novas Tecnologias para Transformação Digital, Princípios Gerais de Auditoria.

**UX, design e aplicações interativas — 204 h**

Animação Digital, Planejamento Visual e Gráfico, Design Thinking, Jogos para Dispositivos Móveis, Design Instrucional com Articulate Storyline 360, LaTeX, UX.

**Pesquisa digital e competência informacional — 13 h**

Mecanismos de Pesquisa Digital em Ambientes Digitais.

</details>

A trilha Cisco Junior Cybersecurity Analyst Career Path (120 h) foi concluída em 21/11/2026. A carga horária não é adicionada separadamente ao total, pois os cursos constituintes já são contabilizados. O catálogo diferencia certificados, declarações de participação e trilhas de aprendizagem; horas nominais não representam tempo líquido de estudo, experiência ou comprovação de proficiência.

[Catálogo completo com cargas horárias individuais, datas e observações documentais](docs/certifications.md) · [Catálogo em inglês](docs/certifications.en.md)

## 06 · Evolução técnica

- Aprofundar algoritmos, estruturas de dados e design de software.
- Aprimorar contratos de API, modelagem de bancos de dados e testes automatizados.
- Validar implantações, acessibilidade, segurança e confiabilidade operacional.
- Documentar decisões técnicas e desenvolver projetos reproduzíveis.

## 07 · Contato

- GitHub: [RMBarros-Dev](https://github.com/RMBarros-Dev)
- Email: [cienciadacomputacaorenan@gmail.com](mailto:cienciadacomputacaorenan@gmail.com)

---

<sub>RMBarros-Dev · Computer Science · Software Development</sub>

<!-- REPOSITORY_METRICS_START -->
### Distribuição de linguagens do portfólio

Métricas pendentes da primeira atualização programada.
<!-- REPOSITORY_METRICS_END -->
