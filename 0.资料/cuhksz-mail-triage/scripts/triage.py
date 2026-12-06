"""triage — 按主题关键词 + 发件人把邮件分到固定几个桶里。

用法：
  python triage.py                 # 先看计划（不写任何东西）
  python triage.py --apply         # 真的移动
  python triage.py --source deleted --apply    # 顺手清「已删除邮件」
  python triage.py --add "关键词=桶名"          # 把新规则写进 rules.json
  python triage.py --stats         # 只看各文件夹现有数量

判定顺序（先命中先用）：
  1) SUBJECT_OVERRIDES —— 主题关键词强制优先（讲座/评教这类，发件人一刀切会误伤）
  2) SENDER_RULES      —— 发件人子串（BlackBoard 代发的作业通知只能这样抓）
  3) rules.json        —— 主题子串，越具体的片段越要靠前

分不掉的**留在原地**，不塞进「待定」——待定只放你主动规则的（比如系统退信）。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
import mailkit as K  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RULES_FILE = os.path.join(HERE, "rules.json")

BUCKETS = ["讲座与学术", "活动与社团", "校园通知与行政", "课程与教务",
           "就业与实习", "图书馆与资源", "系统与IT通知", "待定"]

# 发件人子串 → 桶。按学校实际情况改这里。
SENDER_RULES = [
    ("bbnoreply", "课程与教务"),      # BlackBoard 代发：主题只有「课程名: 项目名」
    ("sdstpg", "课程与教务"),
    ("octe-noreply", "课程与教务"),
    ("sall@", "讲座与学术"),
    ("ce@", "讲座与学术"),
    ("CareerService", "就业与实习"),
    ("st_iea", "就业与实习"),
    ("sds_career", "就业与实习"),
    ("musiclibrary", "图书馆与资源"),
    ("library@", "图书馆与资源"),
    ("itso@", "系统与IT通知"),
    ("itsm@", "系统与IT通知"),
    ("info@overleaf", "系统与IT通知"),
    ("clubsoffice", "活动与社团"),
    ("shcc@", "活动与社团"),
    ("events-noreply", "活动与社团"),
    ("harmonia", "活动与社团"),
    ("bfmo@", "活动与社团"),
    ("minerva", "活动与社团"),
    ("uac@", "活动与社团"),
    ("muse@", "活动与社团"),
    ("shaw@", "活动与社团"),
    ("sme@", "活动与社团"),
    ("SPC@", "活动与社团"),
    ("oalsummer", "校园通知与行政"),
    ("oal@", "校园通知与行政"),
    ("oaloutbound", "校园通知与行政"),
    ("admissions@", "校园通知与行政"),
    ("gs@", "校园通知与行政"),
    ("aso@", "校园通知与行政"),
    ("osainfo", "校园通知与行政"),
]

# 主题关键词优先判定：这些词出现就按它走，不看发件人。
SUBJECT_OVERRIDES = [
    ("Industry Mentor", "就业与实习"),
    ("业界导师", "就业与实习"),
    ("实习必修课", "就业与实习"),
    ("讲座", "讲座与学术"),
    ("Seminar", "讲座与学术"),
    ("Colloquium", "讲座与学术"),
    ("评教", "课程与教务"),
    ("教学评估", "课程与教务"),
]


def load_rules():
    if not os.path.exists(RULES_FILE):
        return []
    with open(RULES_FILE, encoding="utf-8") as f:
        return [tuple(r) for r in json.load(f)]


def save_rules(rules):
    with open(RULES_FILE, "w", encoding="utf-8") as f:
        json.dump([list(r) for r in rules], f, ensure_ascii=False, indent=1)


def bucket_of(subject, rules, sender=""):
    s = subject or ""
    for frag, name in SUBJECT_OVERRIDES:
        if frag in s:
            return name
    for frag, name in SENDER_RULES:
        if frag.lower() in sender.lower():
            return name
    for frag, name in rules:
        if frag in s:
            return name
    return None


def fetch(source, top):
    """source: inbox | deleted | all"""
    if source == "deleted":
        path = "/me/mailFolders/deleteditems/messages"
    elif source == "all":
        path = "/me/messages"
    else:
        path = "/me/mailFolders/inbox/messages"
    out, url = [], f"{path}?$top={top}&$select=id,subject,from,receivedDateTime&$orderby=receivedDateTime desc"
    while url and len(out) < top:
        d = K.get(url)
        out.extend(d.get("value", []))
        url = d.get("@odata.nextLink")
    return out[:top]


def ensure_bucket_folders(plan):
    have = {n: f["id"] for n, f in K.folders().items()}
    made = {}
    for name in {b for b, _ in plan} - set(have):
        r = K.req("POST", "/me/mailFolders", {"displayName": name, "parentFolderId": "msgFolderRoot"})
        if r.status_code >= 400:
            print(f"  建文件夹失败 {name}: {r.status_code} {r.text[:160]}")
            continue
        made[name] = r.json()["id"]
        print(f"  新建文件夹 {name}")
    have.update(made)
    return have


def show_stats():
    fs = K.folders()
    print(f"{'文件夹':<16} {'总数':>6} {'未读':>6}")
    for name, f in sorted(fs.items(), key=lambda x: -x[1].get("totalItemCount", 0)):
        print(f"{name:<16} {f.get('totalItemCount', 0):>6} {f.get('unreadItemCount', 0):>6}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--apply", action="store_true", help="真的移动（默认只预览）")
    p.add_argument("--source", default="inbox", choices=["inbox", "deleted", "all"])
    p.add_argument("--top", type=int, default=200)
    p.add_argument("--add", help='新增规则，形如 "关键词=桶名"')
    p.add_argument("--stats", action="store_true", help="只看文件夹数量")
    p.add_argument("--unmatched", action="store_true", help="只看没分掉的")
    a = p.parse_args()

    rules = load_rules()

    if a.add:
        frag, _, bucket = a.add.partition("=")
        frag, bucket = frag.strip(), bucket.strip()
        if bucket not in BUCKETS:
            raise SystemExit("桶名必须是：" + "、".join(BUCKETS))
        rules = [r for r in rules if r[0] != frag] + [(frag, bucket)]
        save_rules(rules)
        print(f"已写入规则：{frag} → {bucket}（共 {len(rules)} 条）")
        return

    if a.stats:
        show_stats()
        return

    msgs = fetch(a.source, a.top)
    plan, unknown = [], []
    for m in msgs:
        sender = ((m.get("from") or {}).get("emailAddress") or {}).get("address", "")
        b = bucket_of(m.get("subject"), rules, sender)
        (plan.append((b, m)) if b else unknown.append(m))

    print(f"{a.source}: {len(msgs)} 封 → 命中 {len(plan)}，未匹配 {len(unknown)}\n")
    if not a.unmatched:
        for b, m in plan:
            sender = ((m.get("from") or {}).get("emailAddress") or {}).get("address", "")
            print(f"  {b:<10} {m['receivedDateTime'][:10]}  {sender[:26]:<26} {(m.get('subject') or '')[:52]}")
    for m in unknown:
        sender = ((m.get("from") or {}).get("emailAddress") or {}).get("address", "")
        print(f"  {'?未匹配':<10} {m['receivedDateTime'][:10]}  {sender[:26]:<26} {(m.get('subject') or '')[:52]}")

    if not a.apply:
        print("\n[预览] 没有改动任何邮件。确认无误后加 --apply")
        return
    if not plan:
        print("没有可移动的邮件")
        return

    ids = ensure_bucket_folders(plan)
    ok, bad = K.move_many([(m["id"], ids[b]) for b, m in plan if b in ids])
    print(f"\nDONE ok={ok} bad={bad}")
    if unknown:
        print(f"仍有 {len(unknown)} 封未匹配，留在原地；加规则：python triage.py --add \"关键词=桶名\"")


if __name__ == "__main__":
    main()
