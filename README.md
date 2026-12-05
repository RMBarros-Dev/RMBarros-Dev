# Renan Monteiro Barros

[English](README.en.md) · [Español](README.es.md)

Sou graduando em Ciência da Computação na Universidade Cruzeiro do Sul. Desenvolvo projetos acadêmicos e experimentais de engenharia de software com foco em **APIs HTTP, modelagem de dados, testes automatizados e aplicações web**. Para avaliar meu trabalho, comece pelos [testes HTTP do Api-Connect](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/test/app.test.js) ou pela [arquitetura do Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/docs/architecture/README.md).

![Banner do portfólio de Renan Monteiro Barros](assets/brand/banner.svg)

## Projetos em destaque

Os links de evidência apontam para commits específicos. Para reproduzir um estudo, use o mesmo commit indicado nos links, sem credenciais nem dados reais. Os comandos abaixo descrevem como verificar cada projeto; não são uma alegação de que os testes foram executados nesta revisão editorial.

### Olokuti Digital · MVP acadêmico

- **Problema:** organizar catálogo e tarefas operacionais em um ambiente de estudo de comércio sustentável.
- **Decisão:** usar um monólito modular em Django, com módulos separados para catálogo, contas, operações, relatórios e auditoria. Templates renderizados no servidor e atualizações parciais com HTMX permitem implementar os fluxos sem manter uma SPA independente.
- **Como verificar:** em um ambiente virtual com Python 3.12, siga a [instalação](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/README.md#08--local-installation) e execute `python -m pytest -q`. Os [testes de grupos e permissões](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/tests/test_roles.py) são um ponto de entrada para conferir as regras de acesso.
- **Limite:** protótipo sem vínculo institucional nem integração comercial. A suíte usa SQLite; não comprova o comportamento do PostgreSQL em produção.

### Instituto Nova Esperança · projeto de site institucional

- **Problema:** publicar e manter conteúdo institucional em vários idiomas.
- **Decisão:** gerar páginas HTML por localidade, compartilhar recursos e usar scripts Node.js para checar consistência entre idiomas. A [arquitetura](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/6622aa932286bcc4e91666b4ed394531936246b5/docs/architecture/README.md) mostra onde o conteúdo, o build e o cache PWA se encontram.
- **Como verificar:** com Node.js 22, execute `npm run qa`, `npm run test:i18n` e `npm run build`, conforme o [workflow de CI](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/6622aa932286bcc4e91666b4ed394531936246b5/.github/workflows/ci.yml).
- **Limite:** o site é estático; o build não demonstra entrega de formulários nem conformidade integral de acessibilidade.

### Api-Connect · laboratório de APIs

- **Problema:** comparar a organização de serviços HTTP em Node.js/Express e .NET Aspire sem pressupor que as duas trilhas têm o mesmo contrato.
- **Decisão:** manter as implementações independentes. No Express, rotas, validação, controladores e estado em memória têm responsabilidades distintas; na trilha .NET, o AppHost coordena a API e o cliente web. Veja os [diagramas](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/docs/architecture/README.md).
- **Como verificar:** com Node.js 22, execute `npm ci` e `npm test`. Os [testes HTTP](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/test/app.test.js) iniciam o servidor em uma porta efêmera e verificam, entre outros comportamentos, o ciclo de criação, leitura, atualização e exclusão.
- **Limite:** o exemplo Express usa dados sintéticos em memória e não possui autenticação ou autorização; não deve ser exposto como serviço de produção.

### Jogo da Adivinhação · exercício em C#

- **Problema:** praticar regras de jogo e validação de entradas sem atrelar toda a lógica ao console.
- **Decisão:** separar a [avaliação de palpites e a interpretação de respostas](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o/RegrasDaPartida.cs) da interação com o terminal, para testar essas regras sem depender de entrada interativa.
- **Como verificar:** com .NET 10, execute `dotnet test "Jogo da Adivinhação.slnx"`. A [suíte xUnit](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs) cobre limites, resultado do palpite e respostas para jogar novamente.
- **Limite:** os testes de regras não cobrem uma partida interativa completa; o tratamento de fim de entrada durante a partida é um próximo passo.

Outros projetos: [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop), protótipo de loja digital, e [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario), simulação de operações bancárias em console.

## Competências demonstradas

- **Contratos HTTP e testes de integração:** [teste do ciclo CRUD no Express](https://github.com/RMBarros-Dev/Api-Connect/blob/805cb324aff4481b8b446b124c70c81b6d9d73b2/test/app.test.js).
- **Modularidade e controle de acesso:** [arquitetura Django](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/docs/architecture/README.md) e [testes de permissões](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/407824a8473558441d1e3ca3ba3a26d9af963096/tests/test_roles.py).
- **Internacionalização e validação automatizada:** [scripts de QA, idiomas e build](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/6622aa932286bcc4e91666b4ed394531936246b5/package.json).
- **Isolamento de regras e testes unitários:** [regras em C#](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o/RegrasDaPartida.cs) e [casos de teste xUnit](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/7653fb28c0e0bd05b13db29411ba517c1e0ffc7b/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs).

## Formação

- **Bacharelado em Ciência da Computação**, Universidade Cruzeiro do Sul Virtual. Em andamento.
- **Técnico em Administração integrado ao Ensino Médio**, ETE Professora Célia Siqueira (PE). Concluído em 2022.
- **Formação complementar:** [catálogo com instituições, cargas horárias e notas documentais](docs/certifications.md). Carga nominal não equivale a experiência profissional nem a proficiência demonstrada.

## Contato

[Repositórios no GitHub](https://github.com/RMBarros-Dev?tab=repositories) · [E-mail](mailto:cienciadacomputacaorenan@gmail.com)

## Métricas de código

Os gráficos e valores abaixo usam a classificação do GitHub Linguist nos seis repositórios do portfólio. A distribuição por tamanho dos arquivos não mede proficiência, qualidade ou esforço.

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
