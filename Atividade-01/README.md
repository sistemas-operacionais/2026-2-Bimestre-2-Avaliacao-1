# Atividade 1 — Expressões regulares

## 1. Requisito

Encontrar identificadores no formato `CH-` seguido de exatamente quatro algarismos ASCII (`0` a `9`). A busca não pode aceitar correspondências parciais quando houver uma letra ou um algarismo ASCII imediatamente antes ou depois do identificador.

A solução foi escrita em C++, conforme solicitado, usando a biblioteca padrão `<regex>`. O enunciado original apresenta exemplos em Python; esta entrega adapta a atividade para C++.

## 2. Exemplos definidos

### Válidos
- `CH-2048`
- `(CH-0007)`
- `Chamado CH-1234 aberto`

### Inválidos
- `XCH-2048`
- `CH-20480`
- `CH-20A8`

## 3. Prompt inicial

"Em C++, usando a biblioteca padrão de expressões regulares, crie uma solução para localizar códigos no formato CH- seguido de exatamente quatro algarismos ASCII. Não aceite correspondências parciais quando houver letras ou algarismos ASCII imediatamente antes ou depois. Apresente exemplos válidos e inválidos e uma bateria de testes."

## 4. Hipótese inicial e diagnóstico

Uma primeira hipótese simples seria procurar diretamente por `CH-[0-9]{4}`. Ela encontra o formato básico, mas não verifica os limites do identificador.

Contraexemplos:
- Entrada: `XCH-2048`. A busca simples encontra `CH-2048`, mas o esperado é nenhuma correspondência.
- Entrada: `CH-20480`. A busca simples encontra `CH-2048`, mas o esperado é nenhuma correspondência.

Diagnóstico: faltava verificar o caractere anterior e o seguinte. A expressão precisava impedir que o código estivesse dentro de uma sequência maior de letras ou algarismos.

## 5. Refinamento e solução final

A expressão utilizada em C++ é:

```regex
(^|[^A-Za-z0-9])(CH-[0-9]{4})(?![A-Za-z0-9])
```

- `^` permite que o código esteja no começo do texto.
- `|` representa uma alternativa.
- `[^A-Za-z0-9]` aceita um caractere anterior que não seja letra ASCII nem algarismo.
- `(CH-[0-9]{4})` captura o identificador: o prefixo `CH-` e quatro algarismos.
- `(?![A-Za-z0-9])` impede que exista uma letra ASCII ou algarismo logo depois do código.

O programa lê o segundo grupo da correspondência, pois o primeiro grupo guarda o início do texto ou o separador anterior.

### Observação sobre C++

O `std::regex` usa a sintaxe ECMAScript por padrão e não oferece lookbehind. Por isso, em vez de usar `(?<![A-Za-z0-9])`, a solução captura o começo do texto ou o caractere separador anterior com `(^|[^A-Za-z0-9])`. O lookahead negativo continua sendo usado para conferir o caractere seguinte.

## 6. Testes realizados

O arquivo `main.cpp` contém testes automatizados para:
- código no meio do texto;
- código entre parênteses;
- prefixo inválido antes do código;
- cinco algarismos em vez de quatro;
- letra no lugar de algarismo;
- texto vazio;
- código no começo e no fim;
- vários códigos no mesmo texto;
- letras e algarismos colados ao código;
- pontuação adjacente;
- letras acentuadas adjacentes;
- sublinhado adjacente.

O sublinhado (`_`) é aceito como separador porque o enunciado proíbe correspondência parcial dentro de sequências de letras e algarismos, e `_` não pertence a esses conjuntos. A regra considera letras ASCII (`A-Z` e `a-z`) e algarismos ASCII (`0-9`) como bloqueadores; caracteres acentuados são tratados como separadores.

## 7. Limitações e alternativa

A expressão valida o formato do identificador, não verifica se o chamado realmente existe no sistema. Além disso, a regra de limite adotada considera letras ASCII e algarismos ASCII; se o requisito mudar para considerar letras Unicode, será necessário rever a implementação e os testes.

Para tarefas simples de texto, funções como `find`, `substr` e verificações caractere por caractere também podem ser suficientes. Para estruturas aninhadas, como HTML com tags aninhadas, é melhor usar um parser próprio em vez de tentar resolver tudo com regex.

## 8. Uso de IA

Foi utilizada uma ferramenta de IA como apoio para propor, revisar e testar a expressão regular e para organizar a solução em C++. A solução foi conferida com exemplos positivos, negativos e casos de borda. O estudante deve revisar o código e seguir as orientações do professor sobre a declaração do uso de IA.
