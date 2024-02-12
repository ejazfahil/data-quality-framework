"""HTML report 2024-02-12"""
from datetime import datetime

class ValidationReport:
    def __init__(self, table: str): self.table = table; self.checks = []
    def add(self, name, ok, detail=""): self.checks.append((name,ok,detail))
    def to_html(self):
        rows = "".join(f"<tr><td>{n}</td><td>{"✅" if ok else "❌"}</td><td>{d}</td></tr>"
                       for n,ok,d in self.checks)
        return (f"<h2>Validation: {self.table} — {datetime.utcnow():%Y-%m-%d %H:%M}</h2>"
                f"<table><tr><th>Check</th><th>Status</th><th>Detail</th></tr>{rows}</table>")
