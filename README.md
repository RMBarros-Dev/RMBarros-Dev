# Renan Monteiro Barros

**Graduando em Ciência da Computação · Desenvolvimento de software**

[English](README.en.md) · [Español](README.es.md) · [E-mail](mailto:cienciadacomputacaorenan@gmail.com)

![Monograma RM em cobre e marfim sobre fundo verde escuro](assets/brand/banner.svg)

[Sobre mim](#sobre-mim) · [Formação acadêmica](#formação-acadêmica) · [Capacitações e certificados](#capacitações-e-certificados) · [Linguagens e ferramentas](#linguagens-e-ferramentas) · [Projetos em destaque](#projetos-em-destaque) · [Colaboração, segurança e licença](#colaboração-segurança-e-licença)

## Sobre mim

Sou graduando em Ciência da Computação na Universidade Cruzeiro do Sul Virtual e técnico em Administração. A formação técnica me ajuda a olhar para um sistema pelo lado de quem usa: quais informações precisam ser confiáveis, onde um processo pode falhar e o que torna o trabalho mais simples.

Na programação, meu foco é **desenvolvimento backend, APIs HTTP, bancos relacionais e testes automatizados**. Também desenvolvo interfaces web para acompanhar o caminho completo, da entrada de dados à resposta na tela. Gosto de transformar regras de um problema em código que dá para testar, documentar e revisar.

- **Backend e dados:** Organizar rotas, validação e regras de negócio; modelar dados e separar a persistência da lógica de aplicação.
- **Qualidade de software:** Escrever testes de regras, integração e navegação; usar GitHub Actions para verificar mudanças.
- **Interfaces e documentação:** Construir interfaces web, documentar como rodar o projeto e explicar o que o protótipo ainda não cobre.

<a name="formação"></a>

## Formação acadêmica

- **Bacharelado em Ciência da Computação** · Universidade Cruzeiro do Sul Virtual · **Em andamento**. Áreas de interesse: algoritmos, estruturas de dados, engenharia de software e bancos de dados.
- **Técnico em Administração integrado ao Ensino Médio** · ETE Professora Célia Siqueira, Pernambuco · **Concluído em 2022**. Essa formação complementa a computação com fundamentos de processos, organização e gestão.

## Capacitações e certificados

O [catálogo completo](docs/certifications.md) reúne **45 registros de formação e 2.136 horas declaradas**. As horas são as cargas nominais dos documentos, não tempo líquido de estudo nem uma medida de proficiência.

| Instituição ou grupo emissor | Registros | Horas | Exemplos documentados |
|---|---:|---:|---|
| Universidade Cruzeiro do Sul / Virtual | 14 | 1.520 h | Programação Avançada (140 h), Desenvolvimento Ágil (120 h), Armazenamento e Gestão de Dados (160 h) e Arquiteturas em Nuvem (110 h). |
| FGV Online | 17 | 222 h | Introdução à Ciência de Dados (60 h), SQL (24 h), Git e GitHub (15 h) e desenvolvimento web com CSS e HTML (15 h). |
| Cisco Networking Academy / UNICSUL e SENAI-SC/LAB365 | 8 | 220 h | Python Essentials 1 (30 h), fundamentos de redes (22 h), segurança de endpoint (27 h) e defesa de redes (27 h). |
| Enap | 6 | 174 h | Soluções Preditivas com R e Python (25 h), IA e Transformação Digital (15 h) e Big Data em Apoio à Tomada de Decisão (25 h). |

**Trilha Cisco Junior Cybersecurity Analyst:** concluída em 2026, com 120 h documentadas. A carga da trilha não é somada novamente ao total, pois seus cursos já aparecem no catálogo.

## Linguagens e ferramentas

A lista separa o que aparece no código do portfólio do que conheci em capacitações. Frameworks, linguagens de marcação e ferramentas ficam identificados como tais.

- **Python:** Django no Olokuti Digital: regras de acesso, módulos de catálogo e operações e testes com pytest.
- **C#:** ASP.NET Core e .NET no Hydra e no Api-Connect; simulação bancária e regras de jogo com xUnit.
- **JavaScript:** APIs com Node.js/Express no Api-Connect; funcionalidades web e scripts de validação no Instituto.
- **TypeScript:** Componentes e estado de interface em React no Hydra Digital Shop.
- **SQL:** Modelagem e persistência relacional com PostgreSQL e SQL Server LocalDB nos projetos correspondentes. Estudo complementar de SQL pela FGV.
- **HTML e CSS · marcação e estilo:** Páginas responsivas, templates e recursos compartilhados nos projetos web.
- **R · capacitação:** Introdução à programação e automação na FGV e soluções preditivas com R e Python na Enap. Não apresento R como experiência de produção.
- **Ferramentas de engenharia:** Git e GitHub, GitHub Actions, pytest, xUnit, Chromium/Playwright e CodeQL, conforme o projeto.

## Projetos em destaque

Os projetos abaixo são acadêmicos ou experimentais. Os links de evidência apontam para commits específicos para facilitar a revisão.

### [Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital) · MVP acadêmico de catálogo e operações

- **Objetivo:** Praticar a organização de produtos e o acompanhamento de tarefas em um mesmo sistema.
- **Como foi feito:** Monólito modular em Django, com catálogo, contas, operações, relatórios e auditoria. O controle de acesso usa grupos e permissões; a interface usa templates e HTMX.
- **Evidência:** [Arquitetura](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/c0b69b994d71a709f49f6a71faf1568b5cefa298/docs/architecture/README.md) · [Testes de permissões](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/c0b69b994d71a709f49f6a71faf1568b5cefa298/tests/test_roles.py)
- **Limite:** Protótipo sem integração comercial ou vínculo institucional.

### [Api-Connect](https://github.com/RMBarros-Dev/Api-Connect) · Laboratório de APIs HTTP

- **Objetivo:** Comparar a organização de serviços HTTP em dois ecossistemas.
- **Como foi feito:** Implementações independentes em Node.js/Express e .NET Aspire. A trilha Express separa rotas, validação e controladores; os testes exercitam o ciclo CRUD.
- **Evidência:** [Teste de integração do CRUD](https://github.com/RMBarros-Dev/Api-Connect/blob/5dddbb0b359a07e0c2189e344f3a78f4e9918776/test/app.test.js)
- **Limite:** A trilha Express usa dados voláteis e não é uma API de produção.

### [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop) · Loja digital experimental

- **Objetivo:** Integrar catálogo, biblioteca e carrinho em um projeto full stack.
- **Como foi feito:** React e TypeScript na interface, ASP.NET Core na API e EF Core com SQL Server LocalDB. O .NET Aspire coordena os componentes no ambiente local.
- **Evidência:** [Regressão de navegação no navegador](https://github.com/RMBarros-Dev/Hydra-Digital-Shop/blob/953fcf1f91b305824bbbafb46309502a077b1754/frontend/tests/router-regression.mjs)
- **Limite:** O checkout é demonstrativo; não movimenta dinheiro.

### [Instituto Nova Esperança](https://github.com/RMBarros-Dev/instituto-nova-esperanca) · Site institucional multilíngue

- **Objetivo:** Organizar conteúdo por idioma sem duplicar todos os recursos da interface.
- **Como foi feito:** Páginas estáticas localizadas, conteúdo JSON, recursos PWA e scripts Node.js para validar idiomas e build.
- **Evidência:** [Scripts de QA, idiomas e build](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/13b655f9efb75d1969d03ae4602ca2719fdb3c6d/package.json)
- **Limite:** Os testes automatizados não certificam conformidade integral de acessibilidade.

### [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario) · Simulação de operações em console

- **Objetivo:** Treinar regras de negócio e separação entre domínio e persistência.
- **Como foi feito:** Simulação de créditos, débitos e transferências em C# com serviços, repositórios em arquivo ou memória e testes xUnit. Valores monetários usam decimal.
- **Evidência:** [Workflow de build e testes](https://github.com/RMBarros-Dev/Sistema-Bancario/blob/2d753dbe9ba9fd12efe92bc0a3734b6ba1fe6acb/.github/workflows/dotnet.yml)
- **Limite:** É um exercício educacional, não um serviço financeiro.

### [Jogo da Adivinhação](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o) · Jogo de console em C#

- **Objetivo:** Separar regras de jogo, validação de entradas e interação com o terminal.
- **Como foi feito:** Avaliação do palpite e leitura da resposta para jogar novamente são testadas separadamente. A fonte de aleatoriedade pode ser controlada durante os testes.
- **Evidência:** [Testes xUnit das regras](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/bbcd295cdc3277420c52d54403f20a92aae3855d/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs)
- **Limite:** Aplicação local, sem rede, contas ou persistência.

[Todos os repositórios](https://github.com/RMBarros-Dev?tab=repositories)

## Colaboração, segurança e licença

[Código de conduta](CODE_OF_CONDUCT.md) · [Como contribuir](CONTRIBUTING.md) · [Licença MIT](LICENSE) · [Relatos de segurança](SECURITY.md)

Este repositório reúne o perfil e o portfólio. Cada projeto vinculado tem sua própria documentação e licença. Para segurança ou conduta, use os canais privados indicados nas políticas.

## Métricas de código

Distribuição por tamanho dos arquivos nos repositórios do portfólio segundo o GitHub Linguist. Não é uma pontuação de domínio, qualidade ou esforço.

<!-- REPOSITORY_METRICS_START -->
### Distribuição de linguagens do portfólio (GitHub Linguist)

![Distribuição de linguagens do repositório](assets/metrics/repository-languages.svg)

| Linguagem | Bytes de código | Participação |
|---|---:|---:|
| HTML | 1.576.874 | 62,42% |
| JavaScript | 604.212 | 23,92% |
| CSS | 133.586 | 5,29% |
| Python | 109.893 | 4,35% |
| C# | 63.451 | 2,51% |
| TypeScript | 27.548 | 1,09% |
| PowerShell | 10.527 | 0,42% |
| Procfile | 97 | 0,00% |

_Total de bytes de código contabilizados: 2.526.188._

<!-- REPOSITORY_METRICS_END -->
