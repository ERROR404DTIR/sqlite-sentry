#!/usr/bin/env python3
"""Read-only SQLite integrity and schema summary."""
import argparse,sqlite3,sys
def audit(path):
 c=sqlite3.connect("file:"+path+"?mode=ro",uri=True)
 try:
  integrity=[r[0] for r in c.execute("PRAGMA integrity_check")];fk=list(c.execute("PRAGMA foreign_key_check"));tables=[]
  for (name,) in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"):
   q='"'+name.replace('"','""')+'"';rows=c.execute("SELECT COUNT(*) FROM "+q).fetchone()[0];idx=list(c.execute("PRAGMA index_list('"+name.replace("'","''")+"'")));tables.append((name,rows,len(idx)))
  return integrity,len(fk),tables
 finally:c.close()
def test():
 c=sqlite3.connect(":memory:");c.execute("create table t(id integer primary key)");assert c.execute("pragma integrity_check").fetchone()[0]=="ok";c.close();print("sqlite-sentry self-test: OK")
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("database",nargs="?");p.add_argument("--self-test",action="store_true");a=p.parse_args()
 if a.self_test:test();return 0
 if not a.database:p.error("provide a SQLite file")
 try:
  integrity,fk,tables=audit(a.database);print("Integrity:",", ".join(integrity));print("Foreign-key violations:",fk)
  for n,r,i in tables:print(f"{n}: {r} rows, {i} indexes")
  return 1 if integrity!=["ok"] or fk else 0
 except (OSError,sqlite3.Error,ValueError) as e:print("error:",e,file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
