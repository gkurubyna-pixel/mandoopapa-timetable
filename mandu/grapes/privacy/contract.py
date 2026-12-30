"""이 업무의 작업 인수, 공개 가능한 결과, 파일 판별 규칙."""

CONTRACT_VERSION = 1
FILE_ARGS = {}
RESULT_FIELDS = {
    "privacy.preview": {'files', 'hashes', 'issues', 'kinds', 'ready', 'students', 'teachers'},
    "privacy.create": {'files', 'kinds', 'students', 'teachers'},
}
FILE_FIELDS = {}
EXTENSIONS = ()
SAVED = ()
COPY = ()
INTERNAL = True
