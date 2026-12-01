from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.database import Base
from app.services.mission_planner import plan_mission


def main():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        for strategy in ("Simplex", "TMR"):
            run = plan_mission(db, "Synthetic reference mission", 12, "Deep Space", 90, 2.5, 0.75, strategy)
            print(
                f"{strategy:7} dose={run.accumulated_tid_krad:.3f} krad "
                f"model_survival={run.estimated_survival_rate:.4f} "
                f"adaptive_survival={run.adaptive_survival_rate:.4f}"
            )
    engine.dispose()


if __name__ == "__main__":
    main()
