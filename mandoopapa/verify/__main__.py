"""CLI: python -m mandoopapa.verify 파일.manduy [--json]

종료 코드: 0 = HARD 위반 없음, 1 = 위반 있음, 2 = 파일을 읽을 수 없음.
"""

import json
import sys

from . import verify_file


def _print_text(result):
    for tid in sorted(result['terms']):
        t = result['terms'][tid]
        if not t['checked']:
            note = t.get('note', '결과 없음')
            print(f'{tid}학기: 검증 생략 ({note})')
            continue
        if t['violations']:
            print(f'{tid}학기: 위반 {len(t["violations"])}건')
            for v in t['violations']:
                print(f'  [{v["code"]}] {v["where"]} — {v["detail"]}')
        else:
            print(f'{tid}학기: 위반 없음 (필수 조건 모두 통과)')
        teachers = t['report'].get('teachers', {})
        hard = [f'{n}({d["max_consecutive"]}연속)'
                for n, d in teachers.items()
                if d['max_consecutive'] >= 4 or d['days_6plus'] > 0]
        if hard:
            print(f'  참고(실패 아님): 부담 교사 — {", ".join(hard[:8])}'
                  + (' 등' if len(hard) > 8 else ''))
        print(f'  엔진 자체 판정: {t["engine_verdict"] or "(없음)"}')


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    as_json = '--json' in argv
    if as_json:
        argv.remove('--json')
    if len(argv) != 1:
        msg = '사용법: python -m mandoopapa.verify 파일.manduy [--json]'
        if as_json:
            print(json.dumps({'ok': False, 'terms': {}, 'error': msg},
                            ensure_ascii=False))
        else:
            print(msg)
        return 2
    result = verify_file(argv[0])
    if as_json:
        # --json 을 쓰면 오류·성공 어느 쪽이든 항상 JSON 하나만 출력한다.
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if result['error']:
            return 2
        return 0 if result['ok'] else 1
    if result['error']:
        print(result['error'])
        return 2
    _print_text(result)
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
