"""Local agent operations event ledger; no process execution."""
import sqlite3
from .recorder import Recorder
from contextlib import closing

class Operations(Recorder):
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS tasks(scope TEXT,id TEXT,goal TEXT,mode TEXT,state TEXT,PRIMARY KEY(scope,id))")
            db.execute("CREATE TABLE IF NOT EXISTS events(scope TEXT,task TEXT,id TEXT,kind TEXT,reference TEXT,PRIMARY KEY(scope,task,id))")
        super().__init__(path)
    def create(self,scope,id,goal,mode="observe"):
        if mode not in ("observe","coordinate","execute") or not all(isinstance(x,str) and x.strip() for x in (scope,id,goal)):
            raise ValueError("Invalid task")
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("INSERT INTO tasks VALUES(?,?,?,?,?)",(scope,id,goal,mode,"planned"))
    def record(self,scope,task,id,kind,reference):
        if kind not in ("claim","observation","test_evidence","blocked","review") or not all(isinstance(x,str) and x.strip() for x in (scope,task,id,reference)):
            raise ValueError("Invalid evidence")
        with closing(sqlite3.connect(self.path)) as db,db:
            if not db.execute("SELECT 1 FROM tasks WHERE scope=? AND id=?",(scope,task)).fetchone(): raise ValueError("Unknown task")
            return db.execute("INSERT OR IGNORE INTO events VALUES(?,?,?,?,?)",(scope,task,id,kind,reference)).rowcount==1
    def report(self,scope,task):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT id,kind,reference FROM events WHERE scope=? AND task=? ORDER BY id",(scope,task)).fetchall()
