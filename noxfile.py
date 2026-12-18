import nox
from laminci import convert_executable_md_files, upload_docs_artifact
from laminci.nox import (
    SYSTEM,
    build_docs,
    install_lamindb,
    login_testuser1,
    run,
    run_pre_commit,
)

nox.options.default_venv_backend = "none"


@nox.session
def lint(session: nox.Session) -> None:
    run_pre_commit(session)


@nox.session
def build(session):
    install_lamindb(session, branch="main", extras="full,gcp,zarr_v2")
    convert_executable_md_files()
    run(session, f"uv pip install {SYSTEM} .[dev,use_case]")
    # vitessce requires zarr<3, and therefore upper limits spatialdata<0.5.0
    run(session, f"uv pip install {SYSTEM} spatialdata<=0.5.0")
    run(session, "lamin login")
    run(session, "pytest -s tests")


@nox.session
def docs(session):
    build_docs(session, strict=True)
    run(session, "lamin disconnect")
    upload_docs_artifact()
