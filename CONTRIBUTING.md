# Guia de contribuição

Este repositório mantém o perfil e o portfólio de Renan Monteiro Barros. Correções são bem-vindas, especialmente em documentação, traduções, links, acessibilidade e organização do conteúdo. Para um problema de código em um projeto do portfólio, use o repositório daquele projeto.

## Escolha o canal certo

| Situação | Onde registrar |
|---|---|
| Erro de texto, tradução, link ou navegação | [Issues do repositório](https://github.com/RMBarros-Dev/RMBarros-Dev/issues) |
| Correção pronta para revisão | Pull Request com contexto e validação |
| Credenciais, dados pessoais ou falhas de segurança | Canal privado da [política de segurança](SECURITY.md) |
| Assédio ou outra violação de conduta | Canal privado do [código de conduta](CODE_OF_CONDUCT.md) |

## Prepare a alteração

1. Confira se já existe uma Issue para a mesma proposta. Discuta mudanças amplas antes de editar vários arquivos.
2. Abra uma branch para uma mudança por vez. Use o [README em português](README.md) como referência e confira os equivalentes em [inglês](README.en.md) e [espanhol](README.es.md), quando afetados.
3. Ao corrigir dados acadêmicos ou técnicos, cite uma fonte verificável. Distinga formação, experiência profissional e o que o código demonstra. Para exemplos técnicos, prefira links fixados em commits.
4. Preserve os marcadores `REPOSITORY_METRICS_START` e `REPOSITORY_METRICS_END`. Não altere manualmente o bloco gerado. Informe texto alternativo em imagens e use títulos e rótulos de links claros.
5. Não inclua credenciais, documentos pessoais, IDs de validação desnecessários ou dados de terceiros. Não anexe um certificado original para comprovar uma correção pública.

## Valide antes de abrir o Pull Request

Execute na raiz do repositório, com Python 3.12:

```bash
python -m unittest discover -s tests -v
python scripts/validate_profile.py
```

Os checks locais validam a estrutura do portfólio, referências internas e arquivos SVG. Confira separadamente os links externos que você alterou e abra o README no GitHub para revisar navegação, imagens e leitura em tela estreita.

## O que enviar para revisão

Inclua no Pull Request:

- **Motivo:** o problema e o resultado esperado.
- **Escopo:** arquivos, seções e idiomas afetados.
- **Evidência:** referência pública ou fonte que possa ser verificada sem expor dados pessoais.
- **Validação:** testes executados; para mudanças visuais, uma captura sem informações privadas. Aponte o que não foi possível verificar.

A integração depende da revisão do escopo e dos checks aplicáveis. As contribuições a este repositório seguem a [licença MIT](LICENSE). Os projetos vinculados têm seus próprios arquivos e condições de licença.

## English summary

Use an Issue for ordinary documentation problems and a Pull Request for a focused fix. Keep the affected language versions aligned, preserve generated metrics, and run the two Python commands above. Include the reason, scope, evidence, and validation. Use the [security policy](SECURITY.md) for confidential reports.
