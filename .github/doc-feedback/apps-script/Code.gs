/**
 * 코드베이스 맵 측정 데이터 저장소 (Google Apps Script + Google Sheets)
 *
 * 시트 (없으면 자동 생성)
 *   view       : HTML 열람 기록                 (브라우저, 토큰 없음)
 *   vote       : 도움됨/도움 안 됨/분석 오류 투표 (브라우저, 토큰 없음, 1인 1이슈 1표, 수정 가능)
 *                issue 가 KB-번호면 이슈 설명 문서, KBS-번호면 해결 방안 문서의 의견이다
 *                reason 열에 의견을 저장한다. 수정하면 같은 행을 덮어쓰므로 마지막 값만 남는다
 *   manifest   : HTML이 가리킨 파일 목록        (HTML 생성 파이프라인)
 *   result     : 해결된 이슈별 측정 결과        (GitHub Actions, PR 머지 시)
 *   user_review: 이슈 문서의 검토 버튼 요청     (브라우저, 승인 비밀번호 필요). 비밀번호는 적지 않는다
 *
 * 설정: 프로젝트 설정 > 스크립트 속성
 *   WRITE_TOKEN : GitHub 시크릿 CODEBASE_MAP_TOKEN과 같은 값
 *   SHEET_ID    : (독립 실행형 스크립트일 때만) 데이터를 쌓을 구글 시트 ID. 시트에서 확장 프로그램으로 만든 스크립트라면 비워둔다
 *   APPROVAL_PASSWORD     : 검토 버튼을 누를 때 입력하는 비밀번호. 12자 이상
 *   GITHUB_DISPATCH_TOKEN : kb-benchmark 저장소 하나에만 Contents 쓰기 권한을 준 fine-grained 토큰
 *   처음 한 번은 편집기에서 authorizeExternalRequest 를 실행해 외부 요청 권한을 허용한다
 * 배포: 배포 > 새 배포 > 웹 앱 / 실행: 나 / 액세스: 모든 사용자
 * 코드를 고친 뒤에는 배포 > 배포 관리 > 수정 > 새 버전 으로 다시 배포해야 반영된다.
 */

const HEADERS = {
  view: ['received_at', 'issue', 'viewer', 'page'],
  vote: ['received_at', 'issue', 'viewer', 'vote', 'reason'],
  manifest: ['received_at', 'issue', 'generated_at', 'files'],
  result: [
    'received_at', 'issue', 'pr_number', 'pr_url', 'author', 'merged_at',
    'html_viewed', 'first_viewed_at', 'author_vote',
    'has_manifest', 'file_precision', 'file_recall', 'file_f1',
    'module_precision', 'module_recall', 'module_f1', 'top3_hit',
    'missed_files', 'extra_files', 'notes',
  ],
  user_review: ['received_at', 'issue', 'revision', 'action', 'request', 'result'],
};

// 브라우저에서 오는 기록만 토큰 없이 허용 (HTML 안에 토큰을 넣을 수 없으므로)
const PUBLIC_TYPES = ['view', 'vote', 'user_review']; // user_review 는 비밀번호를 따로 확인한다
const REVIEW_ACTIONS = ['reanalyze', 'rewrite-tests', 'implement'];
const REVIEW_REPOSITORY = 'kub938/kb-benchmark';
const REVIEW_ISSUE_RE = /^KB-(\d+)$/;
const VOTE_ISSUE_RE = /^KBS?-\d+$/; // 이 저장소의 이슈 설명 문서와 해결 방안 문서
const MAX_WRONG_PASSWORDS = 5;
const LOCK_SECONDS = 600;
const VOTES = ['helpful', 'not_helpful', 'wrong'];
const ISSUE_RE = /^[A-Z][A-Z0-9]+-\d+$/;

function doPost(e) {
  let body;
  try {
    body = JSON.parse(e.postData.contents);
  } catch (err) {
    return json_({ ok: false, error: 'invalid_json' });
  }
  const type = body.type;
  if (type === 'read_votes') return json_(readVotes_(body));
  const known = !!HEADERS[type];
  if (!known) return json_({ ok: false, error: 'unknown_type' });
  if (PUBLIC_TYPES.indexOf(type) === -1 && !authorized_(body.token)) {
    return json_({ ok: false, error: 'unauthorized' });
  }
  if (!ISSUE_RE.test(String(body.issue || ''))) {
    return json_({ ok: false, error: 'invalid_issue_key' });
  }
  // 시각은 브라우저/러너 시계가 아니라 서버 수신 시각 사용 (시계 오차 방지)
  body.received_at = new Date().toISOString();

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    if (type === 'vote') return json_(vote_(body));
    if (type === 'user_review') return json_(userReview_(body));
    if (type === 'manifest' && typeof body.files !== 'string') {
      body.files = JSON.stringify(body.files || []);
    }
    append_(type, body);
    return json_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

/**
 * 투표: 한 사용자는 한 HTML(이슈)에 한 표.
 * update: true 면 이미 있는 자기 표와 의견을 고친다. 없으면(예전 HTML) already_voted 로 거절한다.
 */
function vote_(body) {
  const viewer = String(body.viewer || '').trim().toLowerCase();
  if (!viewer || viewer === 'unknown') return { ok: false, error: 'viewer_required' };
  if (VOTES.indexOf(body.vote) === -1) return { ok: false, error: 'invalid_vote' };

  const reason = plainText_(String(body.reason || '').trim().slice(0, 1000));
  const sh = sheet_('vote');
  const values = sh.getDataRange().getValues();
  for (let i = 1; i < values.length; i++) {
    if (values[i][1] === body.issue && String(values[i][2]).toLowerCase() === viewer) {
      if (body.update !== true) {
        return { ok: false, error: 'already_voted', vote: values[i][3] };
      }
      sh.getRange(i + 1, 1, 1, HEADERS.vote.length)
        .setValues([[body.received_at, body.issue, viewer, body.vote, reason]]);
      return { ok: true, vote: body.vote, updated: true };
    }
  }
  append_('vote', {
    received_at: body.received_at,
    issue: body.issue,
    viewer: viewer,
    vote: body.vote,
    reason: reason,
  });
  return { ok: true, vote: body.vote };
}

/** 검토 버튼: 비밀번호를 확인하고 GitHub Actions 의 user-review.yml 을 실행한다 */
function userReview_(body) {
  const props = PropertiesService.getScriptProperties();
  const password = props.getProperty('APPROVAL_PASSWORD');
  const token = props.getProperty('GITHUB_DISPATCH_TOKEN');
  if (!password || password.length < 12 || !token) return { ok: false, error: 'not_configured' };

  const cache = CacheService.getScriptCache();
  const wrong = Number(cache.get('wrong_passwords') || 0);
  if (wrong >= MAX_WRONG_PASSWORDS) return { ok: false, error: 'locked' };
  if (body.password !== password) {
    cache.put('wrong_passwords', String(wrong + 1), LOCK_SECONDS);
    return { ok: false, error: 'wrong_password' };
  }
  cache.remove('wrong_passwords');

  const issue = REVIEW_ISSUE_RE.exec(String(body.issue));
  const revision = Number(body.revision);
  const request = String(body.request || '').trim().slice(0, 4000);
  if (!issue) return { ok: false, error: 'invalid_issue_key' };
  if (REVIEW_ACTIONS.indexOf(body.action) === -1) return { ok: false, error: 'invalid_action' };
  if (!Number.isInteger(revision) || revision < 1) return { ok: false, error: 'invalid_revision' };
  if (body.action !== 'implement' && !request) return { ok: false, error: 'request_required' };

  const res = UrlFetchApp.fetch('https://api.github.com/repos/' + REVIEW_REPOSITORY + '/dispatches', {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json' },
    payload: JSON.stringify({
      event_type: 'user-review',
      client_payload: { issue: issue[1], revision: String(revision), action: body.action, request: request },
    }),
    muteHttpExceptions: true,
  });
  const ok = res.getResponseCode() === 204;
  append_('user_review', {
    received_at: body.received_at, issue: body.issue, revision: String(revision), action: body.action,
    request: plainText_(request), result: ok ? 'started' : 'github_' + res.getResponseCode(),
  });
  return ok ? { ok: true } : { ok: false, error: 'github_' + res.getResponseCode() };
}

/** 주간 프롬프트 개선용: 이 저장소 문서의 투표를 돌려준다. 누가 썼는지는 빼고 보낸다 */
function readVotes_(body) {
  if (!authorized_(body.token)) return { ok: false, error: 'unauthorized' };
  const rows = sheet_('vote').getDataRange().getValues().slice(1)
    .filter(function (r) { return VOTE_ISSUE_RE.test(String(r[1])); })
    .map(function (r) {
      return { received_at: r[0] instanceof Date ? r[0].toISOString() : r[0], issue: r[1], vote: r[3], reason: String(r[4] || '') };
    });
  return { ok: true, rows: rows };
}

/** 편집기에서 한 번 실행해 외부 요청 권한을 허용한다. 아무것도 바꾸지 않는다 */
function authorizeExternalRequest() {
  UrlFetchApp.fetch('https://api.github.com/zen', { muteHttpExceptions: true });
}

/** 의견이 = + - @ 로 시작하면 앞에 공백을 넣어 시트가 수식으로 읽지 않게 한다 */
function plainText_(s) {
  return /^[=+\-@]/.test(s) ? ' ' + s : s;
}

function doGet(e) {
  const p = e.parameter || {};
  if (!authorized_(p.token)) return json_({ ok: false, error: 'unauthorized' });
  if (!HEADERS[p.sheet]) return json_({ ok: false, error: 'unknown_sheet' });

  const values = sheet_(p.sheet).getDataRange().getValues();
  const headers = values.shift();
  let rows = values.map(function (r) {
    const o = {};
    headers.forEach(function (h, i) {
      o[h] = r[i] instanceof Date ? r[i].toISOString() : r[i];
    });
    o.viewed_at = o.received_at; // view 시트용 별칭
    return o;
  });
  ['issue'].forEach(function (k) {
    if (p[k]) rows = rows.filter(function (r) { return String(r[k]) === p[k]; });
  });
  return json_({ ok: true, rows: rows });
}

function append_(type, body) {
  const row = HEADERS[type].map(function (h) {
    const v = body[h];
    if (v === undefined || v === null) return '';
    return typeof v === 'string' ? v.slice(0, 45000) : v;
  });
  sheet_(type).appendRow(row);
}

function authorized_(token) {
  const expected = PropertiesService.getScriptProperties().getProperty('WRITE_TOKEN');
  return !!expected && token === expected;
}

function sheet_(name) {
  const sheetId = PropertiesService.getScriptProperties().getProperty('SHEET_ID');
  const ss = sheetId ? SpreadsheetApp.openById(sheetId) : SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.getRange('A:AF').setNumberFormat('@'); // 시각 문자열이 Date로 바뀌지 않게
    sh.appendRow(HEADERS[name]);
    sh.setFrozenRows(1);
  }
  return sh;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
