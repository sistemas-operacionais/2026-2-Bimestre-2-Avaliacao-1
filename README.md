# Engenharia de prompts e expressões regulares em Go

Atividade da disciplina de Sistemas Operacionais: praticar o ciclo **prompt → teste → diagnóstico → refinamento** usando expressões regulares e testes reproduzíveis. A implementação foi adaptada para Go e pode ser executada em Docker, sem instalar Go na máquina host.

## Requisito

Extrair de um texto todos os identificadores `CH-` seguidos por exatamente quatro algarismos ASCII (`0` a `9`). Não aceitar uma correspondência parcial quando houver uma letra ou algarismo imediatamente antes ou depois do identificador. Pontuação e `_` podem ser separadores.

Para os limites do identificador, esta implementação considera letras e algarismos Unicode. Assim, `éCH-1234` e `CH-1234é` são rejeitados. O conteúdo do código, porém, aceita somente os algarismos ASCII especificados.

Exemplos válidos: `CH-2048`, `(CH-0007)`, `CH-1111, CH-2222`.

Exemplos inválidos: `XCH-2048`, `CH-20480`, `CH-20A8`, `éCH-1234`, `CH-1234é`.

## Registro do refinamento

### Prompt inicial

> Em Go, proponha uma expressão regular para localizar códigos no formato `CH-` seguido de exatamente quatro algarismos ASCII. Não aceite correspondências parciais se houver uma letra ou algarismo imediatamente antes ou depois. Explique como testar positivos e negativos.

### Hipótese inicial e contraexemplos

A hipótese inicial foi usar apenas `CH-[0-9]{4}`. Ela encontra a sequência procurada, mas não valida seus limites:

| Entrada | Encontrado pela hipótese | Esperado |
| --- | --- | --- |
| `XCH-2048` | `CH-2048` | nenhum |
| `CH-20480` | `CH-2048` | nenhum |
| `CH-20A8` | nenhum | nenhum |

O primeiro contraexemplo mostra um falso positivo; o segundo mostra que quatro dígitos podem ser apenas o começo de um código maior.

### Diagnóstico e refinamento

Go usa RE2 no pacote padrão `regexp`, que não oferece lookbehind nem lookahead. Em vez de tentar portar diretamente a regex Python do enunciado, a solução usa a regex para localizar candidatos `CH-[0-9]{4}` e valida o caractere anterior e posterior em Go. Essa verificação também permite tratar letras acentuadas explicitamente.

> A hipótese `CH-[0-9]{4}` retornou `CH-2048` para `XCH-2048`, mas eu esperava nenhuma correspondência. Também retornou `CH-2048` para `CH-20480`. Em Go, use apenas a biblioteca padrão. Explique a limitação de lookarounds em `regexp` e proponha a menor solução que encontre os candidatos e rejeite aqueles com letra ou algarismo Unicode imediatamente antes ou depois. Mantenha os dígitos do código restritos a ASCII e inclua testes para pontuação, texto vazio e letras acentuadas.

## Solução final

O padrão `CH-[0-9]{4}` encontra os candidatos. Para cada candidato, o programa decodifica o rune adjacente e rejeita a correspondência se ele for letra ou algarismo Unicode (`unicode.IsLetter` / `unicode.IsDigit`). Pontuação, espaços e `_` são aceitos como separadores. O conteúdo do código continua restrito a quatro dígitos ASCII.

Essa separação entre busca e validação de limites é simples de testar e evita lookarounds indisponíveis na biblioteca padrão de Go.

## Testes

Os testes automatizados em `src/go/extractor_test.go` verificam:

- exemplos positivos e negativos do enunciado;
- texto vazio, código no começo/fim, pontuação e códigos repetidos;
- letras e algarismos adjacentes, incluindo letras acentuadas;
- rejeição de algarismos Unicode no próprio código.

Execute localmente com Go:

```sh
go run ./src/go
go run ./src/go "Chamado CH-2048 fechado"
go test ./...
```

Sem argumentos, o programa executa uma demonstração com entradas válidas e inválidas. Argumentos são combinados em um texto e os identificadores encontrados são exibidos.

## Executar com Docker

O Dockerfile compila um binário estático em uma etapa de build e o executa como usuário sem privilégios:

```sh
docker compose run --rm atividade
docker compose run --rm atividade "Chamado CH-2048 fechado"
```

Alternativamente:

```sh
docker build -t regex-chamados .
docker run --rm regex-chamados "Chamado CH-2048 fechado"
```

