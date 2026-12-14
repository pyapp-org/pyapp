import nox
from nox.sessions import Session


@nox.session(
    python=(
        "3.12",
        "3.13",
        "3.14",
        "3.15",
        "3.16",
        "pypy3.10",
    ),
    venv_backend="uv",
)
def tests(session: Session):
    print("▶️ Run tests")
    session.run(
        "uv",
        "run",
        "--all-extras",
        "pytest",
        "--cov",
        "--config-file=pytest.ini",
        external=True,
    )
    session.run(
        "uv",
        "run",
        "coverage",
        "xml",
        "--rcfile=.coveragerc",
        f"-oreports/coverage-{session.python}.xml",
        external=True,
    )
