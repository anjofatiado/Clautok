#!/usr/bin/env python3
import shutil, subprocess, sys, os, platform
def run(cmd):
    print("+ "+" ".join(cmd)); return subprocess.run(cmd)
def check(n):
    p=shutil.which(n); print(f"[{'OK' if p else 'FALTA'}] {n} -> {p or 'nao encontrado'}"); return bool(p)
def main():
    print("== ClauTok setup =="); print(f"{platform.system()} | Python {sys.version.split()[0]}")
    ff=check("ffmpeg"); check("ffprobe"); ytd=check("yt-dlp")
    if not ff:
        print("ffmpeg nao encontrado: macOS brew install ffmpeg | Ubuntu sudo apt install -y ffmpeg | Windows winget install Gyan.FFmpeg")
    if not ytd: run([sys.executable,"-m","pip","install","-U","yt-dlp"])
    req=os.path.join(os.path.dirname(__file__),"requirements.txt")
    run([sys.executable,"-m","pip","install","-r",req])
    print("Whisper padrao: LOCAL sem chave. Para API: export OPENAI_API_KEY=sk-... + CLAUTOK_WHISPER_MODE=api (https://platform.openai.com/api-keys)")
    print("Pronto: python3 scripts/clautok.py setup-check")
if __name__=="__main__": main()
