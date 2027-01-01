from pathlib import Path
import argparse, hashlib, shutil, subprocess, tempfile, zipfile

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Compilar o launcher PT-BR com as bibliotecas do APK original")
parser.add_argument("apk", type=Path)
parser.add_argument("apktool", type=Path)
parser.add_argument("--java", default="java")
args = parser.parse_args()
digest = "fec67ae58f8ad7336b6b611f4719951cc70df3e9f587630d7599c5c0ec4dc2a2"
if hashlib.sha256(args.apk.read_bytes()).hexdigest() != digest:
    parser.error("Use o APK original 0.5.13-launcher-a20-fix1 sem modificações.")

out = root / "dist"
out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp) / "launcher"
    shutil.copytree(root / "launcher", project, ignore=shutil.ignore_patterns("build","dist","lib","original"))
    with zipfile.ZipFile(args.apk) as base:
        libs = [i for i in base.namelist() if i.startswith("lib/arm64-v8a/") and i.endswith(".so")]
        if len(libs) != 7:
            raise ValueError("Conjunto de bibliotecas inesperado")
        for name in libs:
            base.extract(name, project)
        result = Path(tmp) / "launcher.apk"
        subprocess.run([args.java, "-jar", str(args.apktool), "b", str(project), "-p", str(Path(tmp)/"frame"), "-o", str(result)], check=True)
        with zipfile.ZipFile(result) as built:
            if built.testzip() or any(built.read(n) != base.read(n) for n in libs):
                raise ValueError("Falha de integridade")
            if b"APK modificado pelo Hunterlps" not in built.read("classes.dex"):
                raise ValueError("Crédito ausente")
        print(shutil.copyfile(result, out / "Hunterlps-unsigned.apk"))
