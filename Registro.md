# Registro da atividade — Expressões Regulares e Inteligência Artificial

## 1. Requisito em linguagem natural

O objetivo foi desenvolver uma solução em Python capaz de extrair códigos de chamados de um texto.

O código deve seguir o formato `CH-NNNN`, em que:
- `CH-` é um prefixo literal, em letras maiúsculas;
- `NNNN` representa exatamente quatro algarismos ASCII (`0` a `9`);
- os códigos podem aparecer em qualquer posição do texto;
- todas as ocorrências devem ser extraídas, preservando a ordem e as repetições;
- letras ou números imediatamente antes ou depois do código tornam a ocorrência inválida;
- pontuação e underscores podem aparecer nas fronteiras sem invalidar o código.

**Exemplos positivos:**

| Entrada | Resultado esperado |
|---|---|
| `Chamado CH-2048 aberto.` | `['CH-2048']` |
| `CH-2048 e CH-1024` | `['CH-2048', 'CH-1024']` |
| `_CH-2048_` | `['CH-2048']` |
| `CH-2048-A` | `['CH-2048']` |

**Exemplos negativos:**

| Entrada | Resultado esperado |
|---|---|
| `ch-2048` | `[]` |
| `XCH-2048` | `[]` |
| `CH-20480` | `[]` |
| `CH-２０４８` | `[]` |
| `CH-2048CH-1024` | `[]` |

## 2. Prompt inicial e regex sugerida

Foi solicitado à IA que elaborasse uma expressão regular em Python para localizar os códigos conforme os requisitos, utilizando a biblioteca padrão `re` e a função `re.findall()`.

A primeira versão sugerida foi:

```python
r"(?<![^\W_])CH-[0-9]{4}(?![^\W_])"
```

A expressão utiliza:
- `CH-`: identifica o prefixo literal;
- `[0-9]{4}`: exige exatamente quatro algarismos ASCII;
- `(?<![^\W_])`: verifica a fronteira anterior;
- `(?![^\W_])`: verifica a fronteira posterior.

Os dois últimos elementos impedem que o código esteja diretamente ligado a uma letra ou número, sem bloquear pontuação e underscore.

## 3. Testes executados e contraexemplo

A primeira versão passou nos 28 testes iniciais. Entretanto, foi identificado um caso de borda que não havia sido contemplado:

```python
("CH-2048\u0301", [])
```

O caractere `\u0301` representa um acento agudo combinante. O resultado obtido pela V1 foi `['CH-2048']`, embora o esperado fosse uma lista vazia.

Esse caso demonstrou que a expressão original não reconhecia determinadas marcas combinantes Unicode como parte da fronteira do código.

## 4. Diagnóstico e refinamento

Foi enviado à IA um relato reproduzível contendo:
- a expressão regular anterior;
- o código utilizado nos testes;
- a entrada que provocou a falha;
- o resultado obtido e o esperado;
- o requisito que não estava sendo atendido.

A IA identificou que a classe utilizada na V1 não contemplava todas as marcas combinantes Unicode.

**V2:** foi proposta uma alteração utilizando intervalos Unicode explícitos para bloquear algumas marcas combinantes. A versão passou nos 38 testes executados, mas uma análise mais ampla identificou outras marcas que não estavam contempladas.

**V3:** a solução foi modificada para utilizar `unicodedata.category()`, permitindo verificar as categorias Unicode dos caracteres nas fronteiras. A regex passou a localizar candidatos, enquanto funções Python ficaram responsáveis por validar as fronteiras.

Durante a revisão, foi identificado outro caso importante: uma sequência de marcas combinantes no início do texto poderia provocar uma leitura indevida com índice negativo caso a proteção correspondente fosse removida. O teste de regressão adicionado foi:

```python
("\u0483CH-2048.", [])
```

Esse teste também passou na versão final.

## 5. Versão final, explicação e limitação

A versão final utiliza `re.finditer()` para localizar os candidatos e `unicodedata.category()` para verificar as fronteiras.

**Padrão utilizado:**

```python
PADRAO_CANDIDATO = re.compile(
    r"CH-[0-9]{4}"
)
```

**Validação das fronteiras:**

```python
def fronteira_anterior_valida(texto, inicio):
    if inicio == 0:
        return True

    i = inicio - 1

    while i >= 0 and unicodedata.category(texto[i])[0] == "M":
        i -= 1

    if i < 0:
        return False

    return unicodedata.category(texto[i])[0] not in "LN"


def fronteira_posterior_valida(texto, fim):
    return fim == len(texto) or unicodedata.category(texto[fim])[0] not in "LNM"
```

A função principal percorre os candidatos e mantém apenas aqueles que passam pelas duas validações:

```python
def extrair_chamados(texto):
    return [
        candidato.group()
        for candidato in PADRAO_CANDIDATO.finditer(texto)
        if fronteira_anterior_valida(texto, candidato.start())
        and fronteira_posterior_valida(texto, candidato.end())
    ]
```

**Resultado dos testes:** a versão final passou em 79 de 79 testes, executados localmente em Python 3.13.14, com Unicode 15.1.0.

**Limitação identificada:** caracteres de formatação Unicode (`Cf`) não são tratados como parte da fronteira. Por exemplo, `A\u200DCH-2048` é aceito pela implementação, pois o caractere de junção zero-width não é bloqueado. Essa limitação foi identificada e documentada, sem ampliar o escopo da solução.

Uma alternativa seria implementar uma análise mais abrangente de caracteres Unicode e de fronteiras textuais. Entretanto, para os requisitos definidos, a combinação de regex e validação com `unicodedata` foi considerada adequada.

## 6. Prompts utilizados

Os prompts utilizados e suas respectivas respostas podem ser encontrados em: [prompts.md](\prompts.md)
## 7.Declaração de uso de inteligência artificial

Durante a atividade, utilizei o Claude como ferramenta de apoio para a elaboração e o refinamento das expressões regulares, explicação do código, identificação de casos de borda e revisão da solução. Também utilizei o ChatGPT como apoio à compreensão dos diagnósticos, análise dos resultados e organização do registro da atividade.

As sugestões geradas pelas ferramentas foram analisadas e verificadas por meio de testes executados localmente. Identifiquei falhas nas primeiras versões, elaborei contraexemplos e solicitei refinamentos com base nos resultados obtidos. A versão final foi revisada e aprovada após a execução de 79 testes, todos bem-sucedidos.

Não foram utilizados dados pessoais ou registros reais durante os testes. A responsabilidade pela revisão, compreensão e validação da solução permaneceu comigo.