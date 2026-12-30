"""반편성·이동수업."""


def attach(app, core, gate):
    from . import collecting, placement_ws, routes, tasks, views          # noqa: F401  tasks는 부르기만 하면 올라간다
    core.views.update(classes=views.classes, moves=views.moves)
    core.collects.update(collecting.KINDS)
    core.owns.update({x: "placement" for x in (".mban", ".moveplan", ".mbrev", ".mbsep")})
    core.closed["placement"] = ("placement", "publish")          # 학생 이름, 학번, 분리 요청이 들어 있다
    core.services["personal"] = placement_ws.numbered_timetables
    gate.share("placement", "반편성", "/api/placement", work=True)
    routes.attach(app, core)
