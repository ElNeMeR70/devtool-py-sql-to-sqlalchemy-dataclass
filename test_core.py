import unittest
from core import ddl_to_models

class TestDdlMapper(unittest.TestCase):
    def test_generates_models(self):
        out = ddl_to_models("CREATE TABLE audit_logs (id BIGINT PRIMARY KEY, action TEXT);")
        self.assertIn("class AuditLogs:", out["dataclass"])
        self.assertIn("Mapped[int] = mapped_column(primary_key=True)", out["sqlalchemy2"])

if __name__ == "__main__":
    unittest.main()
