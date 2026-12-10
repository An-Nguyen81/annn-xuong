import modal
app = modal.App("ganuna-do-gpu")
im = modal.Image.debian_slim()
def mk(g):
    @app.function(image=im, gpu=g, timeout=120, name=f"f_{g.replace('-','_')}", serialized=True)
    def f():
        import subprocess; return subprocess.run(["nvidia-smi","-L"],capture_output=True,text=True).stdout
    return f
FS = {g: mk(g) for g in ["T4","L4","A10G","L40S","A100-40GB","H100"]}
@app.local_entrypoint()
def main():
    for g, f in FS.items():
        try: print("OK", g, f.remote().strip())
        except Exception as e: print("NO", g, str(e)[:120])
