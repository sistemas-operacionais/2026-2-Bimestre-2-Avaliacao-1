# Validação de Códigos com Expressões Regulares em Python

- Professor: Leonardo Ataide Minora
- Aluno: Rafael Duarte da Silva de brito (Matricula: 20261014040035)
- Disciplina: Sistemas Operacionais / Tads

Este repositório documenta o processo de criação, teste, diagnóstico e refinamento de uma expressão regular (Regex) em Python para validar códigos no formato `CH-XXXX`, com o auxílio de Inteligência Artificial.

---

## 1. Requisitos Propostos

O objetivo é encontrar códigos no formato `CH-` seguido de exatamente quatro algarismos ASCII, sem aceitar correspondências parciais quando houver letras ou algarismos imediatamente antes ou depois do código.

| Status     | Exemplo       | Motivo                                           |
|:---------- |:------------- |:------------------------------------------------ |
| ✅ Válido   | `CH-2048`     | Formato correto                                  |
| ✅ Válido   | `CH-0001`     | Formato correto                                  |
| ✅ Válido   | `CH-9876`     | Formato correto                                  |
| ❌ Inválido | `CH-123`      | Menos de quatro algarismos                       |
| ❌ Inválido | `CH-12345`    | Mais de quatro algarismos                        |
| ❌ Inválido | `CH-ABCD`     | Contém letras                                    |
| ❌ Inválido | `CH-20A8`     | Contém uma letra no lugar de um algarismo        |
| ❌ Inválido | `CH-£±£²£³£´` | Contém algarismos/caracteres Unicode (não ASCII) |

---

## 2. Prompt Inicial (Criado pelo Professor)

> "Você é um assistente de programação que explica suas decisões. Em Python, proponha uma expressão regular para localizar códigos no formato CH- seguido de exatamente quatro algarismos ASCII. Não aceite correspondências parciais quando houver letras ou algarismos imediatamente antes ou depois do código. Considere estes exemplos: positivos `CH-2048`, `(CH-0007)`; negativos `XCH-2048`, `CH-20480`, `CH-20A8`. Explique cada parte da regex, apresente uma versão legível com `re.VERBOSE` e sugira pelo menos três casos de borda. Não afirme que a solução está correta sem testá-la."

---

## 3. Código Gerado pela IA (Primeira Versão)

**IA utilizada:** Gemini

![Imagem 1](https://github.com/user-attachments/assets/e5d1540d-655b-4cee-94ee-53c0aeda3f6e)

---

## 4. Código de Teste e Saída Inicial

![Imagem 2](https://github.com/user-attachments/assets/a074b89d-5076-4424-a035-4a2263e856b4)

**Saída obtida:**

![Imagem](https://github.com/user-attachments/assets/f80d2fec-3c54-4cc9-958a-8c78f2ae9930)

> **Observação:** A saída do terminal do VS Code foi um sucesso, mas foi adicionado mais casos de testes para encontrar possíveis erros.

---

## 5. Adicionando Mais Casos de Teste

![Imagem](https://github.com/user-attachments/assets/79fb0f85-550f-41d9-a14d-aadf3e549668)

**Saída obtida:**

![Imagem](https://github.com/user-attachments/assets/8b39e3c4-75b2-47d7-b6b3-41ebf2538413)

> **Observação:** A Regex não reconheceu o `"á"` como letra, pois `[A-Za-z0-9]` considera apenas letras sem acento e números.

---

## 6. Diagnosticar e Refinar

A Regex anterior era:

```regex
(?<![A-Za-z0-9])CH-[0-9]{4}(?![A-Za-z0-9])
```

Ao executar os testes em Python, foi encontrado o seguinte problema:

* **Entrada:** `áCH-2048`
* **Resultado obtido:** `['CH-2048']`
* **Resultado esperado:** `[]`

**Prompt de refinamento:**

> O requisito é não aceitar correspondências parciais quando houver letras ou algarismos imediatamente antes ou depois do código, incluindo letras acentuadas. Explique a causa do erro, proponha a menor alteração necessária na Regex e atualize os testes. Inclua também exemplos que confirmem que os comportamentos anteriores continuam funcionando.

---

## 7. Código Gerado pela IA depois da Correção

![Imagem](https://github.com/user-attachments/assets/3a1c2e13-b932-4662-87cf-222c90694db2)

> **Observação:** `[^\W_]` significa qualquer letra ou dígito Unicode, exceto `_` (diferente de `\w`, que inclui `_`, e de `[A-Za-z0-9]`, que ignora acentos). Se quiser bloquear `_` também, use `\w` (em vez de `[^\W_]`). *(Resumo gerado pelo próprio Gemini)*

**Saída obtida:**

![Imagem](https://github.com/user-attachments/assets/cfe0d54d-3fcf-4db0-8ed2-b5506746ea46)

*(Resultado da refinagem: A Regex foi ajustada para reconhecer letras acentuadas. Após a correção, todos os testes passaram.)*

---

## 8. Revisão de Legibilidade e Riscos

**Regex corrigida:**

```regex
(?<![^\W_])CH-[0-9]{4}(?![^\W_])
```

**Versão da Regex com `re.VERBOSE`:**

![Imagem](https://github.com/user-attachments/assets/7b33aae7-8470-47ec-98aa-d4ae83894ca4)

### Explicação

A utilização de `re.VERBOSE` permite organizar a expressão regular em várias linhas e adicionar comentários, facilitando sua leitura e manutenção. O funcionamento da Regex permanece o mesmo da versão anterior.

### Observação sobre os riscos

A expressão apresenta baixo risco de backtracking excessivo, pois não utiliza quantificadores aninhados ou repetições complexas. Entretanto, entradas muito grandes devem ser controladas pela aplicação.

---

## 9. Avaliação dos Pontos Solicitados

*(Resposta gerada pelo Gemini com base na etapa anterior)*

| Critério                     | Avaliação Resumida                                                                        |
|:---------------------------- |:----------------------------------------------------------------------------------------- |
| **Limites do identificador** | Parcialmente claros: aceita `_` e sufixos como `-9`.                                      |
| **Exemplos negativos**       | Rejeita os casos inválidos testados.                                                      |
| **Alternativa com `str`**    | Possível, mas menos prática para buscar códigos em textos livres.                         |
| **Leitura e manutenção**     | `re.VERBOSE` facilita a leitura e manutenção da Regex.                                    |
| **Backtracking e tamanho**   | Baixo risco de backtracking; entradas muito grandes devem ser controladas pela aplicação. |

---

## 10. Declaração sobre o Uso de IA

Durante a atividade, foram utilizadas as ferramentas **Gemini** e **ChatGPT** como recursos de apoio na criação, análise e refinamento da expressão regular, na compreensão do código e na revisão dos resumos elaborados ao longo das etapas, incluindo correções gramaticais e melhorias na estruturação dos textos.

**Privacidade:** Durante os testes, foram utilizados apenas exemplos fictícios, sem exposição de dados reais, nomes pessoais ou informações privadas.
