"""정원·시수."""


def attach(app, core, gate):
    from . import routes, tasks, views          # noqa: F401  tasks는 부르기만 하면 올라간다
    from mandu.stem.rules import subjects
    core.views["sisu"] = views.sisu
    core.reruns["sisu.apply_moves"] = subjects.rerun_pairs("candidates")
    core.owns[".sisu"] = "sisu"
    gate.share("sisu", "정원·시수", "/api/sisu", work=True)
    routes.attach(app, core)
