"""이동수업 과목 ↔ 시간표 과목(정원·시수 과목 행) 연결과 학점 대조 (W-037, T-011 W-036 순서 1·2).

반편성 과목 이름(학생 명단)과 편제표 과목 이름이 다를 수 있다(예: 화학 ↔ 화학Ⅰ, 지구과학 ↔ (경남온)지구과학).
정원·시수는 이 둘을 match_move_result(머리말 제거·로마 숫자 통일 → 후보 하나일 때만, 안 되면 앞부분 일치 후보 하나일 때만)로 잇는다.
시간표 4.0은 학년·이름이 똑같아야 교과를 찾으므로(course_bucket) 이름이 다르면 '교과 미지정'이 되어 교사 배정이 멈췄다.

W-039(소유자 결정): 과목명은 입력 단계에서 2022 개정 과목명(+별도 개설 과목)으로 걸러진다. 그래서 여기서 자동으로 잇는 것은
**승인된 표기 변형(앞쪽 괄호 머리말·띄어쓰기)만 다른 같은 이름**뿐이다. 앞부분만 같은 후보(물리학 ↔ 물리학 실험)는 자동으로
잇지 않고 '확인 필요'로 돌려 담당자가 화면에서 짝을 선택해 다시 가져오게 한다(subject_pairs). 정원·시수 반영도 같은 함수를 쓴다.
원본 과목 둘이 대상 한 행으로 모이면 덮어쓰기 전에 멈춘다.

아래는 W-037 당시 설명이다(앞부분 일치 자동 확정은 W-039에서 없앴다).
- 근거가 하나로 정해지고 그 행이 시간표 과목(courses)으로 들어와 있을 때만 잇는다. 잇는 방법은 원본 시간표의
  '과목·교과 연결'(map_move_course)과 같다: 그 학년의 분반 과목 이름과 학생 선택 이름을 시간표 과목 이름으로 바꾸고 교과를 붙인다.
  반편성의 원래 이름은 분반의 source_subject와 결과의 links에 남긴다. 원본 파일(.mban·.moveplan·.sisu)은 바꾸지 않는다.
- 후보가 없거나 여럿이거나, 정원·시수 계산에서 빠진 행(포함 해제)이면 잇지 않고 unlinked로 알린다(이름이 비슷하다고 추정하지 않는다).
"""
from collections import defaultdict

from mandu.stem import catalog

UNKNOWN = "교과 미지정"


class Conflict(ValueError):
    """원본 과목 둘이 대상 한 행으로 모인다 — 저장하지 않는다."""


def selectable(rows, tags, used=(), courses=None):
    """같은 학년·학기에서 선택 가능한 유일한 개설 행. 자동 연결에는 사용하지 않는다."""
    by_name = defaultdict(list)
    for row in rows:
        by_name[catalog.clean(row["name"])].append(row)
    result = {}
    for name, matches in by_name.items():
        if not name or len(matches) != 1 or name in used:
            continue
        row = matches[0]
        if (not row.get("include") or row.get("career") or row.get("mode") != "선택인원"
                or catalog.is_closed(name, tags)):
            continue
        # 시간표 미리보기에서 제외되는 0학점 행이나 유효하지 않은 학점은 직접 연결하지 않는다.
        if "credits" in row:
            try:
                hours = float(row["credits"])
            except (TypeError, ValueError, OverflowError):
                continue
            if isinstance(row["credits"], bool) or not hours.is_integer() or not 1 <= hours <= 12:
                continue
        if courses is not None and not courses.get(row["name"], {}).get("elective"):
            continue
        result[name] = row
    return result


def offer(item, rows, tags, used, courses=None):
    choices = selectable(rows, tags, used, courses)
    near = {catalog.clean(x) for x in item["options"]}
    item["options"] = sorted(choices, key=lambda n: (n not in near, n))
    item["targets"] = [{"name": n, "students": choices[n].get("students"),
                        "sections": choices[n].get("actual")} for n in item["options"]]


def match(name, rows, approved=None, tags=catalog.DEFAULT_TAGS):
    """반편성 과목 name을 정원·시수 행 rows 중 하나에 잇는다. 반환 (행 또는 None, 상태, 후보 이름들).

    상태: same(승인된 표기 변형만 다름) · approved(담당자가 선택한 짝) · candidate(앞부분만 일치 — 확인 필요)
          · ambiguous(같은 이름 행이 여럿) · none(후보 없음)
    """
    same = [r for r in rows if catalog.base(r["name"], tags) == catalog.base(name, tags)]
    if same and approved:
        raise Conflict("이전 확인과 과목 연결 상태가 달라졌습니다. 원래 작업에서 과목 짝을 다시 확인하세요.")
    if len(same) > 1:
        exact = [r for r in same if catalog.clean(r["name"]) == catalog.clean(name)]
        same = exact if len(exact) == 1 else [r for r in same if r.get("include")] if len([r for r in same if r.get("include")]) == 1 else same
    if len(same) == 1:
        return same[0], "same", []
    if len(same) > 1:
        return None, "ambiguous", sorted({r["name"] for r in same})
    key = catalog._loose(name)
    near = [r for r in rows if key and (catalog._loose(r["name"]).startswith(key) or key.startswith(catalog._loose(r["name"])))]
    names = sorted({r["name"] for r in near})
    if approved:
        hit = selectable(rows, tags).get(catalog.clean(approved))
        if hit is None:
            raise Conflict("선택한 편제표 과목이 유일한 개설 과목인지 확인하세요.")
        return hit, "approved", names
    return None, ("candidate" if near else "none"), names


def approved_map(pairs):
    """[{grade, semester, subject, target}] → {(학년, 학기, 과목): 대상}. 모양이 틀리면 ValueError."""
    out = {}
    for x in pairs or []:
        if not isinstance(x, dict) or not all(k in x for k in ("grade", "semester", "subject", "target")):
            raise ValueError("과목 짝은 grade·semester·subject·target을 가져야 합니다.")
        if not all(isinstance(x[k], str) and catalog.clean(x[k]) for k in ("subject", "target")):
            raise ValueError("과목명과 대상 과목명을 확인하세요.")
        if str(x["grade"]) not in ("1", "2", "3") or str(x["semester"]) not in ("1", "2"):
            raise ValueError("과목 짝의 학년과 학기를 확인하세요.")
        key = int(x["grade"]), int(x["semester"]), catalog.clean(x["subject"])
        target = catalog.clean(x["target"])
        if key in out and out[key] != target:
            raise ValueError("한 과목에는 짝을 하나만 고르세요.")
        out[key] = target
    return out


def check_merge(pairs, where):
    """pairs: [(행, 원래 이름)] — 서로 다른 원래 이름이 같은 행으로 모이면 Conflict."""
    seen = {}
    for row, name in pairs:
        key = id(row)
        if key in seen and catalog.clean(seen[key]) != catalog.clean(name):
            raise Conflict(f"{where}: 서로 다른 과목 '{seen[key]}'과(와) '{name}'이(가) 한 과목 '{row['name']}'으로 모입니다. "
                           "저장하지 않았습니다. 과목명을 입력 단계에서 바로잡으세요.")
        seen.setdefault(key, name)


def _rows(annual, grade, sem):
    return [r for r in (annual.get("sisu_source") or {}).get("rows") or []
            if r.get("grade") == grade and r.get("sem") == int(sem) and not r.get("career")]


def rename_choices(term, sem, links):
    """기존 선택 참조(choice_reference)의 그 학기 학생 선택 이름도 같은 연결로 바꾼다(원본 map_move_course와 같다)."""
    names = {(x["grade"], x["subject"]): x["course"] for x in links}
    for st in term.get("choice_reference") or []:
        picks = (st.get("selections") or {}).get(str(sem))
        if picks:
            st["selections"][str(sem)] = [names.get((int(st["grade"]), x), x) for x in picks]


def link(annual, term, sem, waves, students, approved=None, tags=catalog.DEFAULT_TAGS):
    """waves·students(가져올 자료)를 제자리에서 고친다. 반환 (links, unlinked)."""
    courses = defaultdict(dict)
    duplicates = defaultdict(set)
    for c in term.get("courses") or []:
        grade, name = c["grade"], c["name"]
        if name in courses[grade]:
            duplicates[grade].add(name)
        courses[grade][name] = c
    count = defaultdict(int)             # (학년, 과목) → 수강 인원
    for st in students:
        for name in st.get("selections", {}).get(str(sem), []):
            count[int(st["grade"]), name] += 1
    for (grade, name), n in count.items():
        if n and catalog.is_closed(name, tags):
            raise Conflict(f"{sem}학기 {grade}학년: 폐강 과목에 수강생이 있습니다.")
    rooms = defaultdict(int)
    for w in waves:
        for s in w["sections"]:
            rooms[w["grade"], s["subject"]] += 1
    rename, links, unlinked, joined = {}, [], [], defaultdict(list)
    manual = []
    for (grade, name), n_rooms in sorted(rooms.items()):
        if catalog.is_closed(name, tags):
            raise Conflict(f"{sem}학기 {grade}학년: 폐강 과목에 이동수업 분반이 있습니다.")
        target = (approved or {}).get((grade, int(sem), catalog.clean(name)))
        if name in courses[grade]:
            if target or name in duplicates[grade]:
                raise Conflict(f"{sem}학기 {grade}학년: 시간표 과목 '{name}'의 중복 또는 기존 연결을 확인하세요.")
            joined[grade].append(({"name": name, "_course": name}, name))
            continue                     # 이름이 같으면 원본 그대로 이어진다
        rows = _rows(annual, grade, sem)
        row, status, options = match(name, rows, target, tags)
        where = {"grade": grade, "semester": int(sem), "subject": name, "students": count[grade, name], "sections": n_rooms}
        if row is None:
            reason = {"candidate": "앞부분만 같은 후보가 있습니다 — 같은 과목만 선택해서 다시 가져오세요(자동으로 잇지 않음)",
                      "ambiguous": "같은 이름의 정원·시수 행이 여럿입니다",
                      "none": "정원·시수에 같은 과목 행이 없습니다"}[status]
            unlinked.append(dict(where, reason=reason, options=options if status == "candidate" else []))
            if status in ("candidate", "none"):
                manual.append((unlinked[-1], rows))
            continue
        if row["name"] in duplicates[grade]:
            raise Conflict(f"{sem}학기 {grade}학년: 같은 이름의 시간표 과목이 여럿입니다.")
        if status == "approved" and not courses[grade].get(row["name"], {}).get("elective"):
            raise Conflict("시간표의 개설 선택과목을 다시 확인하세요.")
        if catalog.is_closed(row["name"], tags):
            raise Conflict(f"{sem}학기 {grade}학년: 폐강 행에 이동수업 분반을 연결할 수 없습니다.")
        course = courses[grade].get(row["name"])
        if course is None:
            why = "정원·시수 계산에서 빠진 과목 행(포함 해제)" if not row.get("include") else "시간표에 이 과목이 없습니다"
            unlinked.append(dict(where, reason=f"{why}: {row['name']}", options=[]))
            continue
        rename[grade, name] = course
        joined[grade].append(({"name": course["name"], "_course": course["name"]}, name))
        links.append(dict(where, course=course["name"], bucket=course["bucket"], block=row.get("block"), hours=course.get("hours"),
                          basis="담당자 확인" if status == "approved" else "표기 변형(지정 꼬리표·머리말·띄어쓰기)"))
    for grade, pairs in joined.items():
        by_course = {}
        for info, name in pairs:          # 같은 시간표 과목으로 모이는 원래 이름이 둘 이상이면 멈춘다(정확 일치 + 별칭 포함)
            by_course.setdefault(info["_course"], set()).add(name)
        for course_name, names in by_course.items():
            if len(names) > 1:
                raise Conflict(f"{sem}학기 {grade}학년: 서로 다른 과목 {', '.join(sorted(names))}이(가) 시간표 과목 '{course_name}' 하나로 모입니다. "
                               "저장하지 않았습니다. 과목명을 입력 단계에서 바로잡으세요.")
    for item, rows in manual:
        grade = item["grade"]
        used = {catalog.clean(info["_course"]) for info, _ in joined[grade]}
        used.update(catalog.clean(n) for n in duplicates[grade])
        offer(item, rows, tags, used, courses[grade])
        if not item["options"]:
            item["reason"] = "연결 가능한 미사용 개설 과목이 없습니다. 편제표와 시간표의 개설 여부와 중복을 확인하세요."
    for w in waves:
        for s in w["sections"]:
            course = rename.get((w["grade"], s["subject"]))
            if course:
                s["source_subject"] = s["subject"]
                s["subject"], s["bucket"] = course["name"], course["bucket"]
    for st in students:
        picks = st.get("selections", {}).get(str(sem))
        if picks:
            st["selections"][str(sem)] = [rename[int(st["grade"]), x]["name"] if (int(st["grade"]), x) in rename else x for x in picks]
    return links, unlinked


def check_hours(term, sem, waves, wave_map=None):
    """2A: 차수 학점을 과목 학점(시간표 과목 = 정원·시수 행의 시수)과 대조한다.

    - 같은 이동수업(학년·묶음) 안의 차수는 학점이 같아야 한다.
    - 차수의 과목 학점이 서로 다르거나, 넣은 값과 다르면 저장하지 않는다(문제 목록 반환).
    - 다른 묶음이 서로 다른 학점이면 그대로 둔다(공통값 한 칸으로 못 넣으면 위 규칙에 걸려 멈춘다).
    반환 (problems, unverified): unverified는 과목 근거가 없어 확인하지 못한 차수.
    """
    courses = {(c["grade"], c["name"]): c for c in term.get("courses") or []}
    problems, unverified, groups = [], [], defaultdict(set)
    suggest = set()
    for w in waves:
        group = ((wave_map or {}).get("rows", {}).get(f"{sem}|{w['id']}", {}).get("group")
                 or (w["id"].split(":")[1] if w["id"].count(":") >= 2 else "M"))
        if group == "본반":
            group = w["id"]              # 본반 전환 과목은 반·과목마다 따로 선 차수다
        groups[w["grade"], group].add((w["label"], w["hours"]))
        known = {}
        for s in w["sections"]:
            c = courses.get((w["grade"], s["subject"]))
            if c and c.get("hours"):
                known[s["subject"]] = int(c["hours"])
        where = f"{sem}학기 {w['grade']}학년 묶음 {group} {w['label']}차"
        if not known:
            unverified.append({"grade": w["grade"], "semester": int(sem), "group": group, "label": w["label"], "hours": w["hours"]})
            continue
        if len(set(known.values())) > 1:
            text = ", ".join(f"{k} {v}학점" for k, v in sorted(known.items()))
            problems.append(f"{where}: 한 차수 안 과목 학점이 서로 다릅니다({text}). 학점이 다르면 다른 이동수업으로 나눠야 합니다.")
            continue
        credit = next(iter(known.values()))
        suggest.add(credit)
        if w["hours"] != credit:
            text = ", ".join(sorted(known))
            problems.append(f"{where}: 과목({text}) 학점은 {credit}인데 넣은 값은 {w['hours']}입니다.")
    for (grade, group), rows in sorted(groups.items()):
        if len({h for _l, h in rows}) > 1:
            text = ", ".join(f"{lab}차 {h}학점" for lab, h in sorted(rows))
            problems.append(f"{sem}학기 {grade}학년 묶음 {group}: 같은 이동수업 안 차수 학점이 다릅니다({text}).")
    if problems and len(suggest) == 1:
        problems.append(f"확인한 과목 학점이 모두 {next(iter(suggest))}입니다. 이 값을 넣어 다시 가져오세요.")
    elif problems and len(suggest) > 1:
        problems.append(f"확인한 과목 학점이 {', '.join(map(str, sorted(suggest)))}로 나뉩니다. 학점 한 칸으로는 넣을 수 없습니다"
                        "(묶음별 학점은 서버 입력에서만 가능, 화면은 다음 단계).")
    return problems, unverified


def mixed_blocks(term, grades):
    """한 차수에 서로 다른 편제표 선택군 과목이 섞였는지(W-038 순서 2). 반환 [{grade, label, blocks}] — 알림만, 바꾸지 않는다."""
    courses = {(c["grade"], c["name"]): c for c in term.get("courses") or []}
    out = []
    for w in term.get("waves") or []:
        if w["grade"] not in grades:
            continue
        blocks = sorted({str(courses[(w["grade"], s["subject"])].get("block") or "") for s in w["sections"]
                         if (w["grade"], s["subject"]) in courses} - {""})
        if len(blocks) > 1:
            out.append({"grade": w["grade"], "label": w["label"], "blocks": blocks})
    return out


CHOICE_OPTIONS = ("선택군별 운영: 편제표 선택군마다 따로 이동수업을 짠다. 선택군 구조 검사는 맞기 쉬우나, 한 선택군에 같은 시간 교사가 많이 필요해져 교사 배정이 멈출 수 있다.",
                  "반 묶음 이동: 특정 선택군을 몇 반씩 묶어 이동시킨다. 구조와 교사 부담을 나눌 수 있으나 반 묶음 설정을 정해야 한다.",
                  "현재 선택 유지: 섞인 차수를 그대로 둔다. 시간표 편성의 선택군 구조 검사에서 멈출 수 있다.")


def rerun_pairs(field):
    """확인한 과목 짝으로 다시 계산할 때 쓸 짝 목록. field: 결과에서 후보가 든 항목."""
    def merge(value, before, picked):
        allowed = {(x["grade"], x["semester"], catalog.clean(x["subject"]), catalog.clean(target))
                   for x in value.get(field, []) for target in x.get("options", [])}
        chosen = approved_map(picked)
        if not chosen or any((*key, target) not in allowed for key, target in chosen.items()):
            raise ValueError("이 작업에 표시된 미승인 후보 중에서 선택하세요.")
        merged = approved_map(before + picked)
        if len({(g, sem, target) for (g, sem, _), target in merged.items()}) != len(merged):
            raise ValueError("같은 학년·학기의 여러 과목을 한 대상에 연결할 수 없습니다. 과목 짝을 다시 선택하세요.")
        return [dict(grade=g, semester=s, subject=name, target=target) for (g, s, name), target in sorted(merged.items())]
    return merge
