from unittest.mock import patch

import pytest
from fastapi import HTTPException
from sqlmodel import Session

from app.models import AIUsageLog, User
from app.services.monitoring import MonitoringService


def test_check_quota_under_and_over_limit(session: Session):
    user = User(
        email="quota@example.com",
        name="Quota User",
        role="USER",
        status="ACTIVE",
        monthly_token_limit=1000,
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    service = MonitoringService()
    test_engine = session.get_bind()

    with patch("app.services.monitoring.engine", test_engine):
        # Empty usage -> passes
        service.check_quota(user.id)

        # Under limit -> passes
        session.add(
            AIUsageLog(
                user_id=user.id,
                task_type="OBJECT_DETECTION",
                model_name="gemma-4-26b-a4b",
                prompt_tokens=300,
                completion_tokens=200,
                cost=0.0,
                status="SUCCESS",
            )
        )
        session.commit()
        service.check_quota(user.id)

        # Over limit -> raises 403
        session.add(
            AIUsageLog(
                user_id=user.id,
                task_type="OBJECT_DETECTION",
                model_name="gemma-4-26b-a4b",
                prompt_tokens=400,
                completion_tokens=300,
                cost=0.0,
                status="SUCCESS",
            )
        )
        session.commit()
        with pytest.raises(HTTPException) as exc:
            service.check_quota(user.id)
        assert exc.value.status_code == 403
