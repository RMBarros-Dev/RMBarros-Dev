# Estrutura do repositório

Este repositório é o ponto de entrada do perfil GitHub e do portfólio de Renan Monteiro Barros. Não hospeda o código das aplicações; cada projeto mantém seu próprio ciclo de desenvolvimento e documentação técnica.

| Caminho | Responsabilidade |
|---|---|
| `README.md` | Perfil e portfólio em português brasileiro. |
| `README.en.md` | Versão canônica em inglês do perfil e portfólio. |
| `README.pt-BR.md` | Redirecionamento editorial para a versão em português. |
| `README.es.md` | Perfil em espanhol. |
| `assets/brand/banner.svg` | Banner horizontal da identidade visual atual. |
| `assets/brand/logo.svg` | Monograma vetorial RM. |
| `docs/brand/README.md` | Paleta, ativos e regras de aplicação da marca. |
| `docs/certifications.md` | Catálogo documental de formação complementar em português. |
| `docs/certifications.en.md` | Catálogo documental de formação complementar em inglês. |
| `docs/decisions/` | Registros de decisões do repositório. |
| `docs/engineering-standard.md` | Critérios de engenharia e manutenção do portfólio. |
| `scripts/validate_profile.py` | Validação de documentação, recursos SVG e referências locais. |
| `scripts/propose_metrics.sh` | Proposta de atualização das métricas, sem envio à branch principal. |
| `.github/workflows/ci.yml` | Execução automatizada do validador. |
| `CONTRIBUTING.md` | Orientações para alterações. |
| `SECURITY.md` | Política de comunicação de problemas de segurança. |
| `CODE_OF_CONDUCT.md` | Conduta para colaboração. |
| `CHANGELOG.md` | Histórico de alterações do próprio portfólio. |

## Convenções

- Manter os dois READMEs equivalentes em fatos, projetos e informações acadêmicas.
- Descrever tecnologias somente quando houver uso ou configuração verificável.
- Identificar protótipos, simulações e experimentos sem apresentá-los como produtos de produção.
- Não registrar certificações, experiência, métricas ou resultados sem evidência.
- Preservar a identidade visual oficial e utilizar referências relativas para ativos locais.
- Manter a formação complementar documentada nos catálogos bilingues, distinguindo certificados, declarações e trilhas.

## Verificação local

Na raiz, execute `python scripts/validate_profile.py` e `python -m unittest discover -s tests -v`. Os testes de publicação usam um repositório Git local e simulam a interface do GitHub. Eles não configuram segredos, não abrem PRs reais e não alteram a branch padrão.

As métricas do GitHub Linguist descrevem bytes classificados por linguagem, não proficiência ou qualidade do código. Os marcadores das métricas ficam nos dois perfis canônicos: `README.md` (português) e `README.en.md` (inglês). O gráfico é gerado a partir dos seis repositórios com base na classificação feita pelo GitHub.

Se a criação de um PR de métricas falhar sem confirmação, a automação preserva a branch e informa o nome no log. Com a mesma base e os mesmos arquivos gerados, uma nova tentativa reutiliza a branch após verificar seu commit. Se os arquivos mudarem antes da nova tentativa, inspecione a branch anterior e o estado dos PRs antes de decidir se ela pode ser descartada.
