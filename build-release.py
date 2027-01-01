"""Compile Hunterlps 1.0.1 with JDK 17. See RELEASE.md."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from zipfile import ZipFile
from hashlib import sha256
import argparse,shutil
p=Path(__file__).resolve().parent
a=argparse.ArgumentParser()
for name in ['apk','apktool','android','r8']:
    a.add_argument(name,type=Path)
args=a.parse_args()
if sha256(args.apk.read_bytes()).hexdigest()!='cb01c36238458a457d3b08a0457d2433e5c67da23ad624035dc7dc1be37d170a':
    raise ValueError('Use p5r.apk de Brandon04Gonzalez, v0.5.13')
def call(*cmd):
    run(list(map(str,cmd)),check=True)
sources=sorted((p/'java' if (p/'java').is_dir() else p).glob('*.java'))
assert len(sources)==7
with TemporaryDirectory() as folder:
    tmp=Path(folder)
    app=tmp/'app'
    classes=tmp/'classes'
    classes.mkdir()
    frame=tmp/'frame'
    call('javac','-encoding','UTF-8','-source','8','-target','8','-classpath',args.android,'-d',classes,*sources)
    jar=tmp/'classes.jar'
    with ZipFile(jar,'w') as z:
        for f in classes.rglob('*.class'):z.write(f,f.relative_to(classes))
    call('java','-cp',args.r8,'com.android.tools.r8.D8','--release','--min-api','29','--lib',args.android,'--output',tmp,jar)
    call('java','-jar',args.apktool,'d','-s','-p',frame,args.apk,'-o',app)
    shutil.copyfile(tmp/'classes.dex',app/'classes.dex')
    meta=app/'apktool.yml'
    meta.write_text(meta.read_text().replace('versionCode: 22','versionCode: 128').replace('versionName: 0.5.13','versionName: 1.0.1'))
    m=app/'AndroidManifest.xml'
    src=m.read_text(encoding='utf8')
    pkg='io.github.p5rrecomp'
    new='io.github.hunterlps.p5r'
    src=src.replace('package="'+pkg+'"','package="'+new+'"').replace('android:name=".','android:name="'+pkg+'.').replace(pkg+'.logprovider',new+'.logprovider').replace('android:label="P5R"','android:label="Persona 5 Royal"').replace('android:debuggable="true"','android:debuggable="false"')
    m.write_text(src,encoding='utf8')
    with ZipFile(p/'icons.zip') as icons:
        for icon in (app/'res').glob('mipmap-*/*.png'):
            icon.write_bytes(icons.read(icon.relative_to(app/'res').as_posix()))
    (app/'assets').mkdir(exist_ok=True)
    for name in ('LICENSE','THIRD_PARTY_NOTICES.md'):
        shutil.copyfile(p/name,app/'assets'/name)
    result=tmp/'build.apk'
    call('java','-jar',args.apktool,'b',app,'-p',frame,'-o',result)
    with ZipFile(result) as z,ZipFile(args.apk) as base:
        libs=[n for n in base.namelist() if n.endswith('.so')]
        assert len(libs)==7 and all(z.read(n)==base.read(n) for n in libs)
        assert b'APK modificado pelo Hunterlps' in z.read('classes.dex')
        assert z.testzip() is None and z.read('assets/LICENSE')==(p/'LICENSE').read_bytes()
    shutil.copyfile(result,'Hunterlps-unsigned.apk')
