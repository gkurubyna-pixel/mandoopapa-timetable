"""가명 처리. 소유자 결정(2026-12-19)으로 꺼 둔다. 시험은 core.pseudonyms를 켜고 쓴다."""


def attach(app, core, gate):
    from . import routes, tasks          # noqa: F401  tasks는 부르기만 하면 올라간다
    routes.attach(app, core, core.pseudonyms)
