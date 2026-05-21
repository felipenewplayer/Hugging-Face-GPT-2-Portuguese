# Hugging Face GPT-2 Portuguese

Projeto de estudo utilizando Transformers, PyTorch e Hugging Face para geração de texto com um modelo GPT-2 em português.

## Tecnologias
- Python
- Transformers
- PyTorch
- Hugging Face

## Objetivo
Este projeto foi desenvolvido com foco em aprendizado de:
- pipelines de geração de texto
- carregamento de modelos
- tokenização
- inferência local com LLMs

## Modelo utilizado
- pierreguillou/gpt2-small-portuguese

## Exemplo

```python
from transformers import pipeline

gerador = pipeline(
    "text-generation",
    model="pierreguillou/gpt2-small-portuguese"
)

resultado = gerador(
    "A inteligência artificial",
    max_length=100,
    do_sample=True
)

print(resultado[0]["generated_text"])