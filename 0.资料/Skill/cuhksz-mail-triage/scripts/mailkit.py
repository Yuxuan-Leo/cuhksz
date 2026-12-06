"""mailkit — 微软 Graph 邮件读写的最小命令行工具（设备码登录 + 重试 + 批量移动）。

只用委托权限（delegated），不需要 Azure 应用注册、不需要管理员同意：
默认复用微软官方的公开客户端 "Microsoft Graph Command Line Tools"。

命令：
  login                     设备码登录，token 用 DPAPI 加密存本地
  logout                    删除本地 token
  whoami                    打印当前账号
  folders                   列顶层文件夹（含未读数）
  list [--folder inbox] [--top 25] [--days 7] [--unread] [--sender x] [--subject y] [--json]
  read <id> [--chars 1500] [--preview]
  move <id> <文件夹名>
  mark <id> --read|--unread
  mkdir <文件夹名>
  search <关键词> [--top 20]

给别的脚本用：
  import mailkit as K
  K.token(); K.get("/me"); K.req("POST", "/me/messages/<id>/move", {"destinationId": fid})
"""
import argparse
import json
import os
import subprocess
import sys
import time
from urllib.parse import quote

import requests

sys.stdout.reconfigure(encoding="utf-8")

GRAPH = "https://graph.microsoft.com/v1.0"
# 微软自己的公开客户端，允许设备码 + Mail.ReadWrite/Mail.Send 委托权限。
# 想换成自己的应用注册就设环境变量 OAUTH_CLIENT_ID。
CLIENT_ID = os.environ.get("OAUTH_CLIENT_ID", "d3590ed6-52b3-4102-aeff-aad2292ab01c")
TENANT = os.environ.get("OAUTH_TENANT", "common")
SCOPES = os.environ.get(
    "OAUTH_SCOPES",
    "https://graph.microsoft.com/Mail.ReadWrite https://graph.microsoft.com/Mail.Send "
    "offline_access openid profile email",
)

HOME = os.path.join(os.path.expanduser("~"), ".cuhksz-mail")
STORE = os.path.join(HOME, "token.json")
DEVICE_STATE = os.path.join(HOME, "device.json")


# ---------------------------------------------------------------- token 存取
def _dpapi(text, protect=True):
    """用 Windows DPAPI（当前用户）加解密；非 Windows 返回 None。"""
    if os.name != "nt":
        return None
    fn = "Protect" if protect else "Unprotect"
    pre = ("$b=[Text.Encoding]::UTF8.GetBytes($env:MK_BLOB)" if protect
           else "$b=[Convert]::FromBase64String($env:MK_BLOB)")
    post = ("[Convert]::ToBase64String($e)" if protect
            else "[Text.Encoding]::UTF8.GetString($s)")
    ps = (f"Add-Type -AssemblyName System.Security | Out-Null;{pre};"
          f"${'e' if protect else 's'}=[Security.Cryptography.ProtectedData]::{fn}($b,$null,"
          f"[Security.Cryptography.DataProtectionScope]::CurrentUser);{post}")
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                       capture_output=True, text=True, env=dict(os.environ, MK_BLOB=text))
    out = r.stdout.strip()
    return out or None


def load_token():
    if not os.path.exists(STORE):
        return None
    with open(STORE, encoding="utf-8-sig") as f:
        raw = json.load(f)
    if raw.get("enc") == "dpapi":
        plain = _dpapi(raw["blob"], protect=False)
        if plain is None:
            raise SystemExit("token 存在但无法解密（DPAPI 失败），跑一次 login")
        return json.loads(plain)
    return raw


def save_token(tok):
    os.makedirs(HOME, exist_ok=True)
    blob = _dpapi(json.dumps(tok), protect=True)
    if blob:
        payload = {"enc": "dpapi", "blob": blob, "scope": tok.get("scope")}
    else:
        payload = tok  # 非 Windows：明文，权限靠目录保护，务必不要提交到 git
    with open(STORE, "w", encoding="utf-8") as f:
        json.dump(payload, f)


def _refresh(rt):
    r = requests.post(f"https://login.microsoftonline.com/{TENANT}/oauth2/v2.0/token", data={
        "grant_type": "refresh_token", "client_id": CLIENT_ID,
        "refresh_token": rt, "scope": SCOPES,
    }, timeout=40)
    if r.status_code != 200:
        raise SystemExit(f"刷新 token 失败 {r.status_code}: {r.text[:300]}（重新 login）")
    tok = r.json()
    save_token(tok)
    return tok["access_token"]


_tok = None


def token(force_refresh=False):
    global _tok
    if _tok is None:
        _tok = load_token()
    if _tok is None:
        raise SystemExit("还没有登录，先跑：python mailkit.py login")
    if force_refresh:
        rt = _tok.get("refresh_token")
        if not rt:
            raise SystemExit("token 过期且没有 refresh_token，重新 login")
        return _refresh(rt)
    return _tok["access_token"]


# ---------------------------------------------------------------- HTTP 封装
def _sleep_for(r, attempt):
    wait = r.headers.get("Retry-After")
    if wait:
        try:
            return min(float(wait), 120.0)
        except ValueError:
            pass
    return min(2 ** attempt + 1, 60)


def req(method, path, body=None, params=None, tries=7):
    """对 429/5xx 按 Retry-After 退避；401 自动刷新一次。"""
    url = path if path.startswith("http") else GRAPH + path
    r = None
    refreshed = 0
    for attempt in range(tries):
        r = requests.request(method, url, json=body, params=params, timeout=120,
                             headers={"Authorization": "Bearer " + token()})
        if r.status_code == 401 and refreshed < 2:
            token(force_refresh=True)
            refreshed += 1
            continue
        if r.status_code == 429 or 500 <= r.status_code < 600:
            if attempt == tries - 1:
                break
            time.sleep(_sleep_for(r, attempt))
            continue
        return r
    raise SystemExit(f"HTTP {r.status_code if r is not None else '?'} 重试后仍失败: "
                     f"{(r.text[:400] if r is not None else '')}")


def get(path, params=None):
    r = req("GET", path, params=params)
    if r.status_code >= 400:
        raise SystemExit(f"GET {path} -> {r.status_code}: {r.text[:400]}")
    return r.json()


def folders():
    """顶层文件夹 displayName -> id"""
    out, url = {}, "/me/mailFolders?$top=100&$select=id,displayName,totalItemCount,unreadItemCount"
    while url:
        d = get(url)
        for f in d.get("value", []):
            out[f["displayName"]] = f
        url = d.get("@odata.nextLink")
    return out


def folder_id(name):
    if not name or name.lower() in ("inbox", "收件箱"):
        return "inbox"
    fs = folders()
    for dn, f in fs.items():
        if dn.lower() == name.lower() or f.get("id") == name:
            return f["id"]
    raise SystemExit(f"找不到文件夹 {name}；现有：" + "、".join(fs))


def move_many(pairs, batch=20):
    """pairs = [(message_id, folder_id), ...]；返回 (ok, bad)。"""
    ok = bad = 0
    for i in range(0, len(pairs), batch):
        chunk = pairs[i:i + batch]
        body = {"requests": [
            {"id": str(n), "method": "POST",
             "url": f"/me/messages/{quote(mid, safe='')}/move",
             "headers": {"Content-Type": "application/json"},
             "body": {"destinationId": fid}}
            for n, (mid, fid) in enumerate(chunk)]}
        r = req("POST", "/$batch", body)
        if r.status_code >= 400:
            print(f"  batch {i // batch}: HTTP {r.status_code} {r.text[:200]}")
            bad += len(chunk)
            continue
        for resp in r.json().get("responses", []):
            n = int(resp["id"])
            if 200 <= resp["status"] < 300:
                ok += 1
            else:
                bad += 1
                if bad <= 5:
                    mid, _ = chunk[n]
                    print(f"  fail {mid[:20]}.. {resp['status']} {str(resp.get('body'))[:160]}")
    return ok, bad


# ---------------------------------------------------------------- 登录
def cmd_login(_a):
    r = requests.post(f"https://login.microsoftonline.com/{TENANT}/oauth2/v2.0/devicecode",
                      data={"client_id": CLIENT_ID, "scope": SCOPES}, timeout=40)
    if r.status_code != 200:
        raise SystemExit(f"devicecode 失败 {r.status_code}: {r.text[:600]}")
    d = r.json()
    os.makedirs(HOME, exist_ok=True)
    with open(DEVICE_STATE, "w", encoding="utf-8") as f:
        json.dump(d, f)
    print("打开：", d.get("verification_uri"))
    print("输入码：", d.get("user_code"))
    print("（等待你在浏览器里授权…）")
    sys.stdout.flush()

    interval = int(d.get("interval", 5))
    deadline = time.time() + int(d.get("expires_in", 900)) - 5
    while time.time() < deadline:
        time.sleep(interval)
        rr = requests.post(f"https://login.microsoftonline.com/{TENANT}/oauth2/v2.0/token", data={
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
            "client_id": CLIENT_ID, "device_code": d["device_code"],
        }, timeout=40)
        body = rr.json()
        if rr.status_code == 200:
            save_token(body)
            claims = body.get("id_token_claims") or {}
            print("登录成功:", claims.get("preferred_username") or "?")
            print("token 已保存到", STORE)
            return
        err = body.get("error")
        if err in ("authorization_pending", "slow_down"):
            continue
        raise SystemExit(f"授权失败: {err} {body.get('error_description', '')[:300]}")
    raise SystemExit("等待超时，重新 login")


def cmd_logout(_a):
    for p in (STORE, DEVICE_STATE):
        if os.path.exists(p):
            os.remove(p)
    print("已删除本地 token")


# ---------------------------------------------------------------- 查询类命令
def cmd_whoami(_a):
    me = get("/me", {"$select": "displayName,mail,userPrincipalName"})
    print(json.dumps(me, ensure_ascii=False, indent=1))


def cmd_folders(_a):
    for f in sorted(folders().values(), key=lambda x: -x.get("totalItemCount", 0)):
        print(f"{f.get('totalItemCount', 0):>6}  unread={f.get('unreadItemCount', 0):<5} {f['displayName']}")


def _filter(a):
    parts = []
    if a.days:
        since = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - a.days * 86400))
        parts.append(f"receivedDateTime ge {since}")
    if a.unread:
        parts.append("isRead eq false")
    if a.sender:
        parts.append(f"from/emailAddress/address eq '{a.sender}'")
    if a.subject:
        parts.append(f"contains(subject,'{a.subject}')")
    return " and ".join(parts)


def cmd_list(a):
    params = {"$top": a.top, "$orderby": "receivedDateTime desc",
              "$select": "id,subject,from,receivedDateTime,isRead,hasAttachments"}
    q = _filter(a)
    if q:
        params["$filter"] = q
    items = get(f"/me/mailFolders/{a.folder}/messages", params).get("value", [])
    if a.json:
        print(json.dumps(items, ensure_ascii=False, indent=1))
        return
    print(f"folder={a.folder} shown={len(items)} filter={q or '-'}")
    for i, m in enumerate(items, 1):
        frm = ((m.get("from") or {}).get("emailAddress") or {})
        flag = " " if m.get("isRead") else "*"
        print(f"{flag}{i:>3} {m['receivedDateTime'][:16]} {frm.get('address', '?')[:30]:<31} "
              f"{(m.get('subject') or '')[:58]}")


def cmd_read(a):
    m = get(f"/me/messages/{a.id}", {
        "$select": "subject,from,receivedDateTime,body,bodyPreview,isRead,hasAttachments,webLink"})
    print("Subject:", m.get("subject"))
    print("From   :", ((m.get("from") or {}).get("emailAddress") or {}).get("address"))
    print("Date   :", m.get("receivedDateTime"))
    print("Link   :", m.get("webLink"))
    print("-" * 60)
    text = m.get("bodyPreview") if a.preview else ((m.get("body") or {}).get("content") or "")
    print(text[:a.chars])


def cmd_move(a):
    r = req("POST", f"/me/messages/{a.id}/move", {"destinationId": folder_id(a.folder)})
    if r.status_code >= 400:
        raise SystemExit(f"移动失败 {r.status_code}: {r.text[:300]}")
    print("moved ->", a.folder)


def cmd_mark(a):
    r = req("PATCH", f"/me/messages/{a.id}", {"isRead": a.read})
    if r.status_code >= 400:
        raise SystemExit(f"标记失败 {r.status_code}: {r.text[:300]}")
    print("isRead =", a.read)


def cmd_mkdir(a):
    r = req("POST", "/me/mailFolders", {"displayName": a.name, "parentFolderId": "msgFolderRoot"})
    if r.status_code >= 400:
        raise SystemExit(f"创建失败 {r.status_code}: {r.text[:300]}")
    print("created", a.name, r.json().get("id", "")[:16])


def cmd_search(a):
    # $search 走 KQL，不受 $filter 限制
    items = get("/me/messages", {"$search": f'"{a.query}"', "$top": a.top,
                                 "$select": "id,subject,from,receivedDateTime,parentFolderId"}).get("value", [])
    print(f"命中 {len(items)} 封")
    for m in items:
        frm = ((m.get("from") or {}).get("emailAddress") or {}).get("address", "?")
        print(f"  {m['receivedDateTime'][:10]} {frm[:30]:<31} {(m.get('subject') or '')[:56]}")
        print(f"      id={m['id'][:24]}...")


def main():
    p = argparse.ArgumentParser(description="微软 Graph 邮件命令行")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("login", "logout", "whoami", "folders"):
        sub.add_parser(name)

    lp = sub.add_parser("list")
    lp.add_argument("--folder", default="inbox")
    lp.add_argument("--top", type=int, default=25)
    lp.add_argument("--days", type=int)
    lp.add_argument("--unread", action="store_true")
    lp.add_argument("--sender")
    lp.add_argument("--subject")
    lp.add_argument("--json", action="store_true")

    rp = sub.add_parser("read")
    rp.add_argument("id")
    rp.add_argument("--chars", type=int, default=1500)
    rp.add_argument("--preview", action="store_true")

    mp = sub.add_parser("move")
    mp.add_argument("id")
    mp.add_argument("folder")

    kp = sub.add_parser("mark")
    kp.add_argument("id")
    g = kp.add_mutually_exclusive_group(required=True)
    g.add_argument("--read", action="store_true", dest="read")
    g.add_argument("--unread", action="store_false", dest="read")

    dp = sub.add_parser("mkdir")
    dp.add_argument("name")

    sp = sub.add_parser("search")
    sp.add_argument("query")
    sp.add_argument("--top", type=int, default=20)

    a = p.parse_args()
    {"login": cmd_login, "logout": cmd_logout, "whoami": cmd_whoami,
     "folders": cmd_folders, "list": cmd_list, "read": cmd_read, "move": cmd_move,
     "mark": cmd_mark, "mkdir": cmd_mkdir, "search": cmd_search}[a.cmd](a)


if __name__ == "__main__":
    main()
