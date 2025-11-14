tamanho = float(input("Informe o tamanho do arquivo para download (em MB): "))
velocidade = float(input("Informe a velocidade do link de internet (em Mbps): "))
converter = tamanho * 8

tempoDownloadSeg = converter / velocidade
tempoMin = tempoDownloadSeg / 60
print(f"Tempo de download: {tempoMin:.2f} minutos")
