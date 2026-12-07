"""GitHub 자동 작업이 실패하면 사이트 관리자 화면(처리할 일)과 관리자 알림에 남김.
사이트에 이미 공개된 publishable 키로, 누구나 쓸 수 있는 오류 기록(client_errors)에만 한 줄 추가함."""
import json, os, re, urllib.request
cfg = open('assets/cfg.js', encoding='utf-8').read()
URL = re.search(r'https://[a-z0-9]+\.supabase\.co', cfg).group(0); KEY = re.search(r'sb_publishable_[A-Za-z0-9_-]+', cfg).group(0)
wf = os.environ.get('GITHUB_WORKFLOW', '?'); run = '%s/%s/actions/runs/%s' % (os.environ.get('GITHUB_SERVER_URL', 'https://github.com'), os.environ.get('GITHUB_REPOSITORY', ''), os.environ.get('GITHUB_RUN_ID', ''))
row = {'src': 'workflow', 'msg': ('자동 작업 실패 · %s · %s' % (wf, run))[:300], 'route': 'github', 'ua': 'github-actions', 'ver': os.environ.get('GITHUB_SHA', '')[:12]}
req = urllib.request.Request(URL + '/rest/v1/client_errors', data=json.dumps(row).encode(), method='POST',
                             headers={'apikey': KEY, 'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'Prefer': 'return=minimal'})
try: urllib.request.urlopen(req, timeout=30); print('reported', wf)
except Exception as e: print('report failed', e)
