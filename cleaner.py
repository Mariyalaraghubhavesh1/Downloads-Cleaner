from pathlib import Path
import shutil
TYPES={"Images":{".png",".jpg",".jpeg"},"Documents":{".pdf",".docx",".txt"},"Spreadsheets":{".csv",".xlsx"},"Archives":{".zip"},"Other":set()}
def category(p):
 e=Path(p).suffix.lower(); return next((k for k,v in TYPES.items() if e in v),"Other")
def plan(folder):
 p=Path(folder).expanduser()
 if not p.is_dir(): raise ValueError("Folder does not exist")
 return [(x,p/category(x)/x.name) for x in p.iterdir() if x.is_file()]
def organize(items,preview=True):
 out=[]
 for s,d in items:
  if preview: out.append((str(s),str(d),"preview")); continue
  d.parent.mkdir(parents=True,exist_ok=True); shutil.move(str(s),str(d)); out.append((str(s),str(d),"moved"))
 return out
