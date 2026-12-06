import shutil, subprocess
def v(cmd):
    p = shutil.which(cmd)
    if not p: return None
    try: return subprocess.run([cmd, "--version"], capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[0]
    except Exception: return "ok"
print("== Animation Dev: diagnóstico ==")
for c in ["node", "npm", "npx", "git", "python3", "python"]:
    r = v(c); print(f"{'OK ' if r else '-- '} {c:8} {r or 'não encontrado'}")
print("\nSem Node: use os modelos com CDN (funciona só abrindo o index.html).")
print("Com Node: dá para usar Vite (npm create vite@latest) e servir modelos 3D.")
