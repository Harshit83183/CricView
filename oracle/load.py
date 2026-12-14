import csv, getpass, oracledb
from pathlib import Path
with oracledb.connect(user=input('User: '),password=getpass.getpass(),dsn=input('DSN: ')) as c:
 with c.cursor() as cur, open(Path(__file__).parents[1]/'data/cleaned.csv',encoding='utf8') as f:
  cur.execute('DELETE FROM deliveries'); reader=csv.reader(f); next(reader); batch=[]
  for row in reader:
   row[-1]=int(row[-1]=='True'); batch.append([v if v!='' else None for v in row])
   if len(batch)==5000: cur.executemany('INSERT INTO deliveries VALUES ('+','.join(':'+str(i) for i in range(1,19))+')',batch); batch=[]
  if batch: cur.executemany('INSERT INTO deliveries VALUES ('+','.join(':'+str(i) for i in range(1,19))+')',batch)
  c.commit()
