#!/usr/bin/env python3
import sys, json, re
try: data=json.load(sys.stdin)
except: data={}
prompt=data.get("prompt","") or data.get("user_prompt","") or ""
if re.search(r"(youtube\.com|youtu\.be|tiktok\.com|vm\.tiktok\.com|vimeo\.com|\.mp4|\.mov|\.mkv|\.webm)", prompt, re.I):
    print(json.dumps({"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"Detectado video. Use ClauTok: python3 scripts/clautok.py analyze \"<fonte>\" --question \"<pergunta>\", leia PACK.md e OLHE frames antes de responder."}}))
