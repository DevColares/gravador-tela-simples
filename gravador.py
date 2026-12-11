"""Gravador de Tela Simples - portatil, sem instalar nada, sem admin.
Iniciar / Parar com um botao. Salva MP4 na pasta Gravacoes ao lado do .exe.
Video apenas (sem audio) na v1 - audio entra na v2 se ele quiser.
Requer: mss, opencv-python, numpy
Build Windows: build_exe.bat  ->  dist/GravadorTela.exe (arquivo unico)
"""
import os
import sys
import time
import threading
import tkinter as tk
from datetime import datetime

import cv2
import mss
import numpy as np


def pasta_saida():
    # Ao lado do .exe quando empacotado, ao lado do .py quando rodando normal
    base = os.path.dirname(sys.executable) if getattr(sys, "frozen", False) else os.path.dirname(os.path.abspath(__file__))
    pasta = os.path.join(base, "Gravacoes")
    os.makedirs(pasta, exist_ok=True)
    return pasta


class Gravador:
    def __init__(self, root):
        self.root = root
        self.root.title("Gravador de Tela Simples")
        self.root.geometry("320x180")
        self.root.resizable(False, False)

        self.gravando = False
        self.thread = None
        self.inicio = None

        self.lbl = tk.Label(root, text="Pronto para gravar", font=("Segoe UI", 11))
        self.lbl.pack(pady=12)

        self.lbl_tempo = tk.Label(root, text="00:00", font=("Segoe UI", 20, "bold"))
        self.lbl_tempo.pack(pady=4)

        self.btn = tk.Button(root, text="●  Iniciar gravação", font=("Segoe UI", 11),
                             bg="#c0392b", fg="white", width=22, height=2,
                             command=self.alternar)
        self.btn.pack(pady=10)

        self.lbl_arquivo = tk.Label(root, text="", font=("Segoe UI", 8), fg="gray", wraplength=300)
        self.lbl_arquivo.pack()

        # F9 = iniciar/parar, pra nao precisar clicar na janela
        self.root.bind("<F9>", lambda e: self.alternar())

    def alternar(self):
        if not self.gravando:
            self.iniciar()
        else:
            self.parar()

    def iniciar(self):
        self.gravando = True
        self.inicio = time.time()
        self.btn.config(text="■  Parar gravação", bg="#2c3e50")
        self.lbl.config(text="🔴 Gravando... (F9 para parar)")
        self.lbl_arquivo.config(text="")
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()
        self._atualizar_tempo()

    def parar(self):
        self.gravando = False
        self.btn.config(text="●  Iniciar gravação", bg="#c0392b")
        self.lbl.config(text="Pronto para gravar")

    def _atualizar_tempo(self):
        if self.gravando:
            s = int(time.time() - self.inicio)
            self.lbl_tempo.config(text=f"{s // 60:02d}:{s % 60:02d}")
            self.root.after(500, self._atualizar_tempo)
        else:
            self.lbl_tempo.config(text="00:00")

    def _loop(self):
        nome = datetime.now().strftime("gravacao_%Y%m%d_%H%M%S.mp4")
        caminho = os.path.join(pasta_saida(), nome)
        fps = 20.0

        with mss.mss() as sct:
            monitor = sct.monitors[1]  # tela principal
            w, h = monitor["width"], monitor["height"]
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            out = cv2.VideoWriter(caminho, fourcc, fps, (w, h))
            intervalo = 1.0 / fps

            while self.gravando:
                t0 = time.time()
                img = np.array(sct.grab(monitor))
                frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
                out.write(frame)
                espera = intervalo - (time.time() - t0)
                if espera > 0:
                    time.sleep(espera)

            out.release()

        self.lbl_arquivo.config(text=f"Salvo em: Gravacoes\\{nome}")
        self.lbl.config(text="Gravação salva ✓")


if __name__ == "__main__":
    root = tk.Tk()
    Gravador(root)
    root.mainloop()
