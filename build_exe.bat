@echo off
REM Build do Gravador de Tela - roda no Windows, 1 clique, sem admin
REM Gera dist\GravadorTela.exe (arquivo unico, portatil)
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --noconsole --name GravadorTela gravador.py
echo.
echo Pronto: dist\GravadorTela.exe
pause
