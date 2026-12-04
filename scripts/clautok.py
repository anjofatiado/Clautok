#!/usr/bin/env python3
import argparse, subprocess, sys, os, re, json, shutil, hashlib, pathlib
from datetime import datetime
def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
def fmt(s):
    s=int(float(s)); return f"{s//3600:02d}:{(s%3600)//60:02d}:{s%60:02d}" if s>=3600 else f"{s//60:02d}:{s%60:02d}"
def fmt_file(s):
    s=int(float(s)); return f"{s//60:02d}m{s%60:02d}s"
def parse_vtt(path):
    text=[]; cur="00:00"; buf=[]; pat=re.compile(r"(\d+):(\d+):(\d+)\.(\d+) -->")
    for line in pathlib.Path(path).read_text(errors="ignore").splitlines():
        m=pat.search(line)
        if m:
            if buf: text.append(f"[{cur}] {' '.join(buf)}"); buf=[]
            cur=f"{m.group(1)}:{m.group(2)}:{m.group(3)}"; continue
        line=line.strip()
        if not line or line.startswith("WEBVTT") or line.startswith("Kind:") or line.startswith("Language:") or line.isdigit() or "-->" in line: continue
        line=re.sub(r"<[^>]+>","",line)
        if line and (not buf or buf[-1]!=line): buf.append(line)
    if buf: text.append(f"[{cur}] {' '.join(buf)}")
    return "\n".join(text)
def get_duration(video):
    r=run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(video)])
    try: return float(r.stdout.strip())
    except: return 0
def extract_frames(video, out_frames, duration, focus):
    out_frames.mkdir(parents=True, exist_ok=True)
    step=3 if duration<=60 else 10 if duration<=600 else 30
    run(["ffmpeg","-y","-v","error","-i",str(video),"-vf",f"fps=1/{step}",str(out_frames/"base-%04d.jpg")])
    for i,p in enumerate(sorted(out_frames.glob("base-*.jpg"))):
        p.rename(out_frames/f"frame-{i:04d}-{fmt_file(i*step)}.jpg")
    for ft in focus:
        for dt in range(-5,6):
            t=max(0,ft+dt); out=out_frames/f"focus-{int(ft):04d}s-{fmt_file(t)}.jpg"
            if not out.exists(): run(["ffmpeg","-y","-v","error","-ss",str(t),"-i",str(video),"-vframes","1",str(out)])
    frames=sorted(out_frames.glob("frame-*.jpg"))[:12]
    if frames:
        inputs=[]
        for f in frames: inputs+=["-i",str(f)]
        run(["ffmpeg","-y","-v","error"]+inputs+["-filter_complex","scale=320:-1,tile=4x3",str(out_frames/"contact-sheet.jpg")])
    return sorted([str(p) for p in out_frames.glob("*.jpg")])
def whisper_local(audio, out_txt, model):
    try: from faster_whisper import WhisperModel
    except ImportError: return False, "faster-whisper nao instalado"
    print(f"Transcrevendo local faster-whisper ({model})...")
    m=WhisperModel(model, device="cpu", compute_type="int8")
    segs,_=m.transcribe(str(audio))
    lines=[f"[{fmt(s.start)}] {s.text.strip()}" for s in segs]
    pathlib.Path(out_txt).write_text("\n".join(lines), encoding="utf-8"); return True, "whisper-local"
def whisper_api(audio, out_txt):
    key=os.environ.get("OPENAI_API_KEY","")
    if not key: return False, "OPENAI_API_KEY nao definida"
    try:
        import urllib.request, uuid
        b="----"+uuid.uuid4().hex; data=open(audio,"rb").read(); body=b""
        body+=f"--{b}\r\nContent-Disposition: form-data; name=\"model\"\r\n\r\nwhisper-1\r\n".encode()
        body+=f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"audio.wav\"\r\nContent-Type: audio/wav\r\n\r\n".encode()+data+b"\r\n"+f"--{b}--\r\n".encode()
        req=urllib.request.Request("https://api.openai.com/v1/audio/transcriptions", data=body, headers={"Authorization":f"Bearer {key}","Content-Type":f"multipart/form-data; boundary={b}"})
        import json as js
        with urllib.request.urlopen(req, timeout=300) as r: j=js.loads(r.read())
        pathlib.Path(out_txt).write_text(f"[00:00] {j.get('text','')}", encoding="utf-8"); return True, "whisper-api"
    except Exception as e: return False, f"Whisper API falhou: {e}"
def cmd_analyze(args):
    src=args.input; out_base=pathlib.Path(os.environ.get("CLAUTOK_OUT_DIR",".clautok")); vid=hashlib.md5(src.encode()).hexdigest()[:8]; out=out_base/vid; out.mkdir(parents=True, exist_ok=True); (out/"frames").mkdir(exist_ok=True)
    is_url=src.startswith("http://") or src.startswith("https://"); video=out/"video.mp4"; meta={"source":src,"is_url":is_url,"downloaded_at":datetime.now().isoformat(),"question":args.question}
    if is_url:
        if not shutil.which("yt-dlp"): print("ERRO: yt-dlp nao encontrado. Rode python3 scripts/setup.py"); sys.exit(1)
        print(f"Baixando + legendas: {src}")
        r=run(["yt-dlp","-f","bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b","--write-subs","--write-auto-subs","--sub-langs","en,pt,es.*","--sub-format","vtt","--write-info-json","-o",str(out/"video.%(ext)s"),src])
        if r.returncode!=0: print("yt-dlp falhou. Se privado/login, baixe e passe arquivo local."); print(r.stderr[-2000:]); sys.exit(1)
        for cand in out.glob("video.*"):
            if cand.suffix.lower() in (".mp4",".mkv",".webm",".mov"): video=cand; break
        for ij in out.glob("*.info.json"):
            try: meta.update(json.loads(ij.read_text()))
            except: pass
    else:
        p=pathlib.Path(src)
        if not p.exists(): print(f"Arquivo nao encontrado: {src}"); sys.exit(1)
        shutil.copy(p, video); meta["local_file"]=str(p)
    duration=get_duration(video) if shutil.which("ffprobe") else 0; meta["duration_sec"]=duration; meta["duration"]=fmt(duration) if duration else "desconhecida"
    print(f"Duracao: {meta['duration']} | {video}")
    vtts=list(out.glob("*.vtt")); transcript=""; source="nenhuma"
    if vtts:
        chosen=sorted(vtts, key=lambda x: ("auto" in x.name, x.name))[0]; print(f"Legenda: {chosen.name} - usando legenda, pulando Whisper."); transcript=parse_vtt(chosen); source="legendas"
    else:
        print("Sem legenda. Whisper fallback...")
        if not shutil.which("ffmpeg"): print("ERRO ffmpeg. Rode setup."); sys.exit(1)
        audio=out/"audio.wav"; run(["ffmpeg","-y","-v","error","-i",str(video),"-vn","-ac","1","-ar","16000",str(audio)])
        mode=os.environ.get("CLAUTOK_WHISPER_MODE","auto").lower(); model=os.environ.get("CLAUTOK_WHISPER_MODEL","base"); ok=False; msg=""
        if mode=="api": ok,msg=whisper_api(audio, out/"transcript.txt"); source=msg if ok else "falhou-api"
        elif mode=="local": ok,msg=whisper_local(audio, out/"transcript.txt", model); source=msg if ok else "falhou-local"
        else:
            ok,msg=whisper_local(audio, out/"transcript.txt", model)
            if ok: source="whisper-local"
            elif os.environ.get("OPENAI_API_KEY"):
                ok2,msg2=whisper_api(audio, out/"transcript.txt")
                if ok2: source="whisper-api"; ok=True
        if (out/"transcript.txt").exists(): transcript=(out/"transcript.txt").read_text(encoding="utf-8")
        if not ok: print(f"Whisper falhou: {msg}")
    (out/"transcript.txt").write_text(transcript or "(sem transcricao)", encoding="utf-8"); (out/"transcript-source.txt").write_text(source, encoding="utf-8"); (out/"metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    frames=extract_frames(video, out/"frames", duration or 60, args.at or []) if shutil.which("ffmpeg") else []
    pack=[f"# ClauTok PACK - {meta.get('title','Video')}","",f"- Fonte: {src}",f"- Duracao: {meta['duration']}",f"- Transcricao via: {source}",f"- Pergunta: {args.question}",f"- Video: {video}","","## Transcricao com timestamps",transcript or "(sem transcricao)","","## Frames","Olhe os frames com leitura de imagem. contact-sheet = visao geral, focus-* = timestamp perguntado."]
    for f in frames: pack.append(f"- {f}")
    pack+=["","## Instrucao para o Claude","Responda usando O QUE VOCE VIU nos frames + O QUE FOI DITO na transcricao, com MM:SS. Nao invente."]
    (out/"PACK.md").write_text("\n".join(pack), encoding="utf-8")
    print(f"\nOK! Pack em: {out/'PACK.md'} | Frames: {len(frames)} | Transcricao: {source}")
def cmd_check(args):
    print("ffmpeg:", shutil.which("ffmpeg") or "FALTA"); print("ffprobe:", shutil.which("ffprobe") or "FALTA"); print("yt-dlp:", shutil.which("yt-dlp") or "FALTA")
    try: import faster_whisper; print("faster-whisper: OK (local, sem chave)")
    except: print("faster-whisper: FALTA")
    print("OPENAI_API_KEY:", "definida" if os.environ.get("OPENAI_API_KEY") else "nao definida (ok, local nao precisa)"); print("CLAUTOK_WHISPER_MODE:", os.environ.get("CLAUTOK_WHISPER_MODE","auto"))
def main():
    ap=argparse.ArgumentParser(prog="clautok"); sub=ap.add_subparsers(dest="cmd", required=True)
    a=sub.add_parser("analyze"); a.add_argument("input"); a.add_argument("--question", default="Resuma este video com timestamps e descreva o que aparece na tela"); a.add_argument("--at", type=float, action="append", default=[]); a.set_defaults(fn=cmd_analyze)
    t=sub.add_parser("transcript"); t.add_argument("input"); t.add_argument("--question", default="Transcreva"); t.add_argument("--at", type=float, action="append", default=[]); t.set_defaults(fn=cmd_analyze)
    f=sub.add_parser("frames"); f.add_argument("input"); f.add_argument("--question", default="Extrair frames"); f.add_argument("--at", type=float, action="append", default=[]); f.set_defaults(fn=cmd_analyze)
    s=sub.add_parser("setup-check"); s.set_defaults(fn=cmd_check)
    args=ap.parse_args(); args.fn(args)
if __name__=="__main__": main()
