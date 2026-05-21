import json

from fastapi import APIRouter, Depends
from sqlmodel import Session

from ...core import get_session
from ...models import ScannerRun
from ...schemas import ScannerInputs
from ...services.footprint import analyze_scanner
from ...services.streak import update_streak
from ..deps import get_user_or_404

router = APIRouter(prefix="/users", tags=["scanner"])


@router.post("/{user_id}/scanner")
def run_scanner(user_id: str, data: ScannerInputs, session: Session = Depends(get_session)):
    user = get_user_or_404(session, user_id)
    update_streak(user)
    result = analyze_scanner(data)
    run = ScannerRun(
        user_id=user_id,
        inputs_json=json.dumps(result["inputs"]),
        outputs_json=json.dumps(result),
    )
    session.add(user)
    session.add(run)
    session.commit()
    return result
