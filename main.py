import transformers
from transformers import pipeline
import torch

print("CUDA disponível:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
else:
    print("Rodando na CPU")
# gerador = pipeline("text-generation", model="pierreguillou/gpt2-small-portuguese")

# texto = "Em sentindo estrito, ciência refere-se ao sistema de adquirir conhcimento baseado no método científico"
# resultado = gerador(texto,max_length=100,do_sample=True)
# print(print(resultado[0]["generated_text"]))