from fastapi import FastAPI
from pydantic import BaseModel
from PIL import Image
import numpy as np, io, base64, os, pathlib, random

app = FastAPI(title="Generative Design Studio", version="1.0.0")
ASSETS = pathlib.Path("assets"); ASSETS.mkdir(exist_ok=True, parents=True)

class GenIn(BaseModel):
    prompt: str = "stone texture"
    size: int = 256

def seamless_noise(n=256, seed=0):
    rng = np.random.default_rng(seed)
    a = rng.random((n,n))
    # tileable via frequency domain trick (simple wrap)
    img = (a*255).astype(np.uint8)
    return Image.fromarray(img, mode="L")

@app.post("/generate")
def generate(inp: GenIn):
    img = seamless_noise(inp.size, seed=abs(hash(inp.prompt))%2**16)
    rgb = Image.merge("RGB", (img, img, img))
    path = ASSETS / f"{inp.prompt.replace(' ','_')}_{inp.size}.png"
    rgb.save(path)
    return {"file": str(path)}

@app.get("/preview/{name}")
def preview(name:str):
    p = ASSETS / name
    if not p.exists():
        return {"error":"not found"}
    b = p.read_bytes()
    return {"b64": base64.b64encode(b).decode()}
