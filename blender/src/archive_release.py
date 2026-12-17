from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
out=Path(__file__).resolve().parents[1]/'交付'
package=out.with_name('青农大城阳-离线包.zip')
with ZipFile(package,'w',ZIP_DEFLATED,compresslevel=6) as archive:
 for f in sorted(out.rglob('*')):
  if f.is_file() and f.suffix in {'.html','.blend','.md','.csv','.jpg'}:
   archive.write(f,'青农大城阳/'+f.relative_to(out).as_posix())
with ZipFile(package) as archive:
 assert archive.testzip() is None
 print(len(archive.namelist()),package.stat().st_size)

