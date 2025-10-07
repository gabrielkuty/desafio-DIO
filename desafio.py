nome_do_heroi = "Kside"
experiencia = 9008
rank = ""

if experiencia < 1000:
    rank = "Ferro"
elif experiencia >= 1001 and experiencia <= 2000:
    rank = "Bronze"
elif experiencia >= 2001 and experiencia <= 5000:
    rank = "Prata"
elif experiencia >= 5001 and experiencia <= 7000:
    rank = "Ouro"
elif experiencia >= 7001 and experiencia <= 8000:
    rank = "Platina"
elif experiencia >= 8001 and experiencia <= 9000:
    rank = "Ascendente"
elif experiencia >= 9001 and experiencia <= 10000:
    rank = "Imortal"
else:
    rank = "Radiante"

print(f"O herói de nome {nome_do_heroi} está no nivel de {rank}")

