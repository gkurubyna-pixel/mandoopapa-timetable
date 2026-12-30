"""시간표."""


def attach(app, core, gate):
    from . import routes, tasks, teacher_load, timetable_runs, views          # noqa: F401  tasks는 부르기만 하면 올라간다
    from mandu.stem.rules import subjects
    core.views["timetable"] = views.timetable
    core.views["timetable_review"] = views.timetable_review
    core.details["timetable.solve"] = timetable_runs.detail
    core.reruns["timetable.import_moves"] = subjects.rerun_pairs("unlinked")
    core.collects["load"] = teacher_load.Collect()
    core.owns.update({".manduy": "timetable", ".mandu": "timetable"})
    gate.share("timetable", "시간표", "/api/timetable", work=True)
    routes.attach(app, core)
