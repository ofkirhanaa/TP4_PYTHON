import pytest
from sqlalchemy.exc import IntegrityError

from depots import DepotORM
from exceptions import MachineInconnue


@pytest.fixture
def orm(machines):
    d = DepotORM()
    d.ajouter_machines(machines)
    yield d
    d.fermer()


def derniere_revision(depot, machine_id):
    from sqlalchemy.orm import Session
    from modeles import Machine
    with Session(depot.moteur) as s:
        return s.get(Machine, machine_id).derniere_revision


def test_intervention_orm(orm):
    assert orm.enregistrer_intervention("M-02", "2026-10-13", "Sara", 45) == 1
    assert derniere_revision(orm, "M-02") == "2026-10-13"


def test_intervention_orm_machine_inconnue(orm):
    with pytest.raises(MachineInconnue):
        orm.enregistrer_intervention("M-99", "2026-10-13", "Sara", 45)


def test_intervention_orm_tout_ou_rien(orm):
    with pytest.raises(IntegrityError):
        orm.enregistrer_intervention("M-04", "2026-10-14", "Youssef", 0)
    assert derniere_revision(orm, "M-04") is None
