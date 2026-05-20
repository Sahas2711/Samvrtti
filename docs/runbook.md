# Runbook

## API
```powershell
cd E:\Projects\Canarahackathon
python -m uvicorn app.main:app --app-dir apps/api --reload --port 8000
```

## Web
```powershell
cd E:\Projects\Canarahackathon
npm.cmd run dev --workspace apps/web
```

## Demo Script
```powershell
cd E:\Projects\Canarahackathon
@'
import sys
from pathlib import Path
sys.path.insert(0, str(Path("apps/api").resolve()))
from app.orchestration.bus import InMemoryEventBus
from app.orchestration.graph_workflow import DemoWorkflow
result = DemoWorkflow(InMemoryEventBus()).run("doc_rbi_2026_67_fmrd_45")
print(result.status)
print(result.audit_package.html_path)
'@ | python -
```

## Integrity Check
```powershell
cd E:\Projects\Canarahackathon
@'
import sys
from pathlib import Path
sys.path.insert(0, str(Path("apps/api").resolve()))
from app.orchestration.bus import InMemoryEventBus
from app.orchestration.graph_workflow import DemoWorkflow
result = DemoWorkflow(InMemoryEventBus()).run("doc_rbi_2026_67_fmrd_45")
print(result.audit_package.merkle_root)
print(result.audit_package.chain_hash)
'@ | python -
```
