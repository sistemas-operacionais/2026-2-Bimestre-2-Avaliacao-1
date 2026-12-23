# Atividade: expressões regulares em Python

Projeto acadêmico para localizar identificadores `CH-` seguidos de quatro algarismos ASCII. Os limites rejeitam letras e algarismos Unicode adjacentes e permitem pontuação ou sublinhado como delimitadores.

## Executar

Requer Python 3.10 ou superior. No terminal, dentro desta pasta:

```powershell
python main.py
python testes.py
```

Os testes não precisam de dependências externas. Eles comparam cada resultado com o esperado e interrompem a execução com uma mensagem clara em caso de divergência.

## Arquivos

- `main.py`: padrão compilado com `re.VERBOSE` e função `localizar_chamados`.
- `testes.py`: casos válidos, inválidos e de borda executados com `assert`.
- `relatorio.md`: especificação, prompts e respostas da interação, refinamento, evidências e análise crítica.

O relatório registra a interação com o ChatGPT nesta conversa e distingue a análise da IA dos resultados executados localmente.
