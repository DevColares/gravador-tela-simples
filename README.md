# Gravador de Tela Simples

.exe portátil, sem instalar, sem admin. Serve no PC da empresa.

- Um botão: Iniciar / Parar (ou F9)
- Grava a tela cheia em MP4, 20 fps
- Salva em `Gravacoes/gravacao_AAAAMMDD_HHMMSS.mp4`, ao lado do .exe
- v1: só vídeo, sem áudio

## Gerar o .exe no Windows (notebook)

1. Instalar Python 3.12 (python.org, marcar "Add to PATH")
2. Clicar 2x em `build_exe.bat`
3. O .exe sai em `dist/GravadorTela.exe` — é só copiar ele pra onde quiser, não precisa instalar

## Gerar pelo GitHub Actions

Subir pra um repo GitHub: o workflow `build-exe.yml` compila no Windows e deixa o .exe em Actions > Artifacts > GravadorTela-Windows.
