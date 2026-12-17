from pathlib import Path
import os, sys, time, json, hashlib, platform, importlib.metadata
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[key]='1'
import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager
root=Path(__file__).resolve().parent
records=[]
for path in sorted(root.glob('[0-9][0-9]_*.ipynb')):
    print('Menjalankan',path.name,flush=True)
    notebook=nbformat.read(path,as_version=4)
    km=KernelManager(kernel_name='python3')
    km.kernel_spec.argv=[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}']
    start=time.monotonic()
    try:
        NotebookClient(notebook,timeout=900,resources={'metadata':{'path':str(root)}},km=km).execute()
    finally:
        if km.has_kernel:
            km.shutdown_kernel(now=True)
        km.cleanup_resources()
    nbformat.write(notebook,path)
    records.append({'notebook':path.name,'status':'berhasil','detik':round(time.monotonic()-start,2),'code_cells':sum(c.cell_type=='code' for c in notebook.cells),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    print('Berhasil:',path.name,records[-1]['detik'],'detik',flush=True)
packages=['numpy','scipy','pandas','scikit-learn','matplotlib','nltk','nbformat','nbclient','ipykernel']
manifest={'python':platform.python_version(),'waktu_utc':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(),'versi':{p:importlib.metadata.version(p) for p in packages},'notebooks':records}
(root/'hasil_eksekusi.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Seluruh notebook berhasil dijalankan.',flush=True)
