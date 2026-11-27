import datetime as dt
import sqlite3
import unittest
import uuid
from retention import run, iso, UTC

class RetentionTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("""CREATE TABLE feedback (
            id TEXT PRIMARY KEY, status TEXT, mail_status TEXT,
            closed_at TEXT, consent_at TEXT, consent_version TEXT,
            legal_hold INTEGER NOT NULL DEFAULT 0)""")
        self.now = dt.datetime(2026, 11, 27, tzinfo=UTC)

    def tearDown(self):
        self.db.close()

    def add(self, days=None, status="closed", mail="sent", hold=0):
        identifier = str(uuid.uuid4())
        closed = None if days is None else iso(self.now-dt.timedelta(days=days))
        self.db.execute("INSERT INTO feedback VALUES (?,?,?,?,?,?,?)",
                        (identifier,status,mail,closed,None,None,hold))
        self.db.commit()
        return identifier

    def test_purge_boundary_and_hold(self):
        expired = self.add(90)
        older = self.add(91)
        retained = [self.add(89),self.add(None,"new"),self.add(100,hold=1),
                    self.add(100,mail="failed"),self.add(100,status="new")]
        self.assertEqual(run(self.db,"purge",now=self.now),2)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM feedback").fetchone()[0],7)
        self.assertEqual(run(self.db,"purge",apply=True,now=self.now),2)
        self.assertEqual(set(r[0] for r in self.db.execute("SELECT id FROM feedback")),set(retained))

    def test_close_only_once(self):
        identifier = self.add(None,"new")
        self.assertEqual(run(self.db,"close",identifier,now=self.now),1)
        self.assertIsNone(self.db.execute("SELECT closed_at FROM feedback").fetchone()[0])
        self.assertEqual(run(self.db,"close",identifier,True,self.now),1)
        self.assertEqual(run(self.db,"close",identifier,True,self.now),0)
        self.assertEqual(self.db.execute("SELECT closed_at FROM feedback").fetchone()[0],iso(self.now))

    def test_hold(self):
        identifier=self.add(100)
        self.assertEqual(run(self.db,"hold",identifier,True,self.now),1)
        self.assertEqual(run(self.db,"purge",apply=True,now=self.now),0)
        self.assertEqual(run(self.db,"release-hold",identifier,True,self.now),1)
        self.assertEqual(run(self.db,"purge",apply=True,now=self.now),1)

if __name__ == "__main__":
    unittest.main()
