#!/usr/bin/env python3
"""日次リリースチェック → Teams 投稿.

state/daily-watch.yml の repo の GitHub Releases を見て、未通知のリリースがあれば
Teams Workflows の webhook (「webhook アラートをチャットに送る」テンプレート) に
Adaptive Card として POST する。

環境変数:
  TEAMS_WEBHOOK_URL  Workflows の受信 URL。未設定なら送らずにカード JSON を表示 (dry run)
  GITHUB_TOKEN       API レート制限緩和用 (Actions では自動で渡す)
  SEEN_FILE          既読 ID の保存先 (default: .daily-cache/seen.json)
  TEAMS_MENTIONS     メンション先 "upn|表示名,upn|表示名" (公開 repo に書かないよう secret で渡す)
  NOTIFY_ASSIGNEE    GitHub ユーザー名。設定時は新リリースごとに Issue を作ってアサイン(GitHub Mobile のプッシュ通知用)。
                     同じ監視 repo の古い通知 Issue は close し、最新1件だけ open で残す
  GITHUB_REPOSITORY  Issue を作る repo (Actions では自動で入る)
  TEST_MODE          "1" なら既読に関係なく各 repo の最新リリースを1件送る。既読は更新しない
  RELEASES_FIXTURE   テスト用: API の代わりに読む JSON ファイル ({"owner/repo": [release, ...]})
"""
from __future__ import annotations

import base64
import datetime as dt
import json
import os
import pathlib
import re
import sys
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / "state" / "daily-watch.yml"
SEEN_FILE = pathlib.Path(os.environ.get("SEEN_FILE", ROOT / ".daily-cache" / "seen.json"))
JST = dt.timezone(dt.timedelta(hours=9))


def http_json(url: str, data: dict | None = None, token: str | None = None, method: str | None = None):
    headers = {"User-Agent": "quant-watch-daily"}
    if token:  # GitHub API 宛て
        headers["Accept"] = "application/vnd.github+json"
        headers["Authorization"] = f"Bearer {token}"
    body = None
    if data is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode()
    req = urllib.request.Request(url, data=body, headers=headers, method=method or ("POST" if body else "GET"))
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        try:
            return resp.status, (json.loads(raw) if raw else None)
        except ValueError:  # Teams webhook は空/非 JSON を返す
            return resp.status, None


def fetch_releases(repo: str) -> list[dict]:
    fixture = os.environ.get("RELEASES_FIXTURE")
    if fixture:
        return json.loads(pathlib.Path(fixture).read_text()).get(repo, [])
    _, rel = http_json(
        f"https://api.github.com/repos/{repo}/releases?per_page=15",
        token=os.environ.get("GITHUB_TOKEN"),
    )
    return rel


def clean_text(s: str) -> str:
    s = s.strip().lstrip("-*• ").strip()
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)  # [text](url) -> text
    s = re.sub(r"\s+by @[\w.-]+(\[bot\])?", "", s)  # by @user
    s = re.sub(r"\s+in https://github\.com/[^/]+/[^/]+/pull/(\d+)", r" (#\1)", s)
    s = re.sub(r"https://github\.com/[^/]+/[^/]+/pull/(\d+)", r"#\1", s)
    s = re.sub(r"@([\w.-]+)", r"\1", s)  # Teams 上でメンションに見えないように
    return s.strip()


def _cut(s: str, n: int = 180, around: re.Pattern | None = None) -> str:
    """n 文字に切る。around にマッチする語が切り捨て側にあるときは、その語の手前から切り出す"""
    if len(s) <= n:
        return s
    m = around.search(s) if around else None
    if m and m.end() > n - 10:
        start = max(0, m.start() - 50)
        piece = s[start : start + n - 2]
        return ("…" if start else "") + piece.rstrip() + ("…" if start + n - 2 < len(s) else "")
    return s[: n - 1].rstrip() + "…"


_WORD = re.compile(r"[\w.+/-]")


def _bold(s: str, pat: re.Pattern) -> str:
    """マッチ箇所を単語境界まで広げて太字にする (quantiz -> **quantization**)"""
    spans = []
    for m in pat.finditer(s):
        a, b = m.start(), m.end()
        while a > 0 and _WORD.match(s[a - 1]):
            a -= 1
        while b < len(s) and _WORD.match(s[b]):
            b += 1
        while b > a and s[b - 1] in ".,":
            b -= 1
        if spans and a <= spans[-1][1]:
            spans[-1] = (spans[-1][0], max(b, spans[-1][1]))
        else:
            spans.append((a, b))
    for a, b in reversed(spans):
        s = s[:a] + "**" + s[a:b] + "**" + s[b:]
    return s


def extract(body: str, cfg: dict) -> tuple[list[str], int]:
    """リリースノートを「節(;区切り)」単位に分け、量子化語彙を含む節だけを返す.

    - `* **見出し**: 節A (#1); 節B (#2)` 形式は見出しを文脈として残し、節ごとに判定
    - 見出し(## / ### / **太字**)自体が量子化語彙を含むときは、その配下の節を全部採用
    - highlight にマッチした節は ★ 付きで先頭へ。マッチ語は太字
    - 既に出した PR 番号だけで構成される節は重複として除外
    """
    kw = re.compile("|".join(cfg.get("keywords", [])), re.I)
    hi = re.compile("|".join(cfg.get("highlight", [])), re.I) if cfg.get("highlight") else None
    ex = re.compile("|".join(cfg.get("exclude", [])), re.I) if cfg.get("exclude") else None
    skip_sec = re.compile(cfg.get("skip_sections", r"$^"), re.I)
    both = re.compile("|".join([*cfg.get("highlight", []), *cfg.get("keywords", [])]), re.I)

    lines = (body or "").splitlines()
    section, skipping = "", False
    stars, normal, total = [], [], 0
    for raw in lines:
        st = raw.strip()
        if not st:
            continue
        m = re.match(r"^#{1,6}\s+(.*)", st)
        if m:
            section = m.group(1).strip()
            skipping = bool(skip_sec.search(section))
            continue
        if skipping or re.fullmatch(r"[|\s:-]+", st):
            continue
        if st.startswith("|"):  # 表の行 -> "セル / セル"
            st = " / ".join(c.strip() for c in st.strip("|").split("|") if c.strip())
        total += 1
        text = clean_text(st)
        hm = re.match(r"^\*\*(.+?)\*\*:?\s*(.*)$", st.lstrip("-*• ").strip())
        heading, rest = "", text
        pm = re.match(r"^([A-Z][^:;()]{1,40}):\s+(.*)$", text)
        if hm and len(hm.group(1)) <= 60:
            heading = clean_text(hm.group(1)).rstrip(":")
            rest = clean_text(hm.group(2)).lstrip(": ")
        elif pm:  # 太字でない「見出し: 本文」
            heading, rest = pm.group(1).strip(), pm.group(2)
        sec_kw = re.compile(cfg.get("whole_section_keywords", "quantiz"), re.I)
        whole = bool(sec_kw.search(heading) or sec_kw.search(section))
        for clause in re.split(r";\s+", rest):
            clause = clause.strip().rstrip(".")
            if not clause or (ex and ex.search(clause)):
                continue
            star = bool(hi and hi.search(clause))
            if not (star or whole or kw.search(clause)):
                continue
            clause = re.sub(r"^(and|or)\s+", "", clause)
            item = _bold(_cut(clause, 180, hi if star else both), both)
            if heading:
                item = f"{_cut(heading, 40)}: {item}"
            (stars if star else normal).append(("★ " if star else "") + item)

    out, seen_text, seen_prs = [], set(), set()
    for it in stars + normal:
        prs = set(re.findall(r"#(\d{4,6})", it))
        key = re.sub(r"\W+", "", it.lower())
        if key in seen_text or (prs and prs <= seen_prs):
            continue
        seen_text.add(key)
        seen_prs |= prs
        out.append(it)
    return out, total


def parse_mentions(raw: str) -> list[dict]:
    """'upn|表示名,upn|表示名' -> Teams mention entity のリスト"""
    out = []
    for part in (raw or "").split(","):
        part = part.strip()
        if not part:
            continue
        upn, _, name = part.partition("|")
        name = name.strip() or upn.split("@")[0]
        out.append({"type": "mention", "text": f"<at>{name}</at>", "mentioned": {"id": upn.strip(), "name": name}})
    return out


def build_card(repo: str, rel: dict, cfg: dict, mentions: list[dict] | None = None) -> dict:
    hits, total = extract(rel.get("body") or "", cfg)
    max_lines = int(cfg.get("max_lines", 15))
    published = dt.datetime.fromisoformat(rel["published_at"].replace("Z", "+00:00")).astimezone(JST)
    tag = rel["tag_name"]
    title = f"{repo} {tag}" + ("  (pre-release)" if rel.get("prerelease") else "")
    body = []
    if mentions:
        body.append({"type": "TextBlock", "text": " ".join(m["text"] for m in mentions), "wrap": True})
    body += [
        {"type": "TextBlock", "text": f"🚀 {title}", "weight": "Bolder", "size": "Medium", "wrap": True},
        {"type": "TextBlock", "text": f"公開: {published:%Y-%m-%d %H:%M} JST", "isSubtle": True, "spacing": "None", "wrap": True},
    ]
    if hits:
        shown = hits[:max_lines]
        n_star = sum(h.startswith("★") for h in hits)
        more = f"、先頭 {len(shown)} 件を表示" if len(hits) > len(shown) else ""
        body.append({"type": "TextBlock", "text": f"量子化関連 {len(hits)} 件 (★ focus {n_star} 件{more})", "weight": "Bolder", "wrap": True})
        body += [{"type": "TextBlock", "text": "・" + h, "wrap": True, "spacing": "None"} for h in shown]
    else:
        body.append({"type": "TextBlock", "text": f"量子化関連の記述なし (本文 {total} 行)", "wrap": True})
    content = {
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "type": "AdaptiveCard",
        "version": "1.4",
        "msteams": {"width": "Full"},
        "body": body,
        "actions": [{"type": "Action.OpenUrl", "title": "リリースノートを開く", "url": rel["html_url"]}],
    }
    if mentions:
        content["msteams"]["entities"] = mentions
    return {
        "type": "message",
        "attachments": [{"contentType": "application/vnd.microsoft.card.adaptive", "contentUrl": None, "content": content}],
    }


def build_issue(repo: str, rel: dict, cfg: dict) -> tuple[str, str]:
    """GitHub Mobile の「アサイン」プッシュ通知用 Issue のタイトルと本文"""
    hits, total = extract(rel.get("body") or "", cfg)
    max_lines = int(cfg.get("max_lines", 15))
    published = dt.datetime.fromisoformat(rel["published_at"].replace("Z", "+00:00")).astimezone(JST)
    n_star = sum(h.startswith("★") for h in hits)
    title = f"[release] {repo} {rel['tag_name']}" + (" (pre-release)" if rel.get("prerelease") else "")
    if hits:
        head = f"量子化関連 {len(hits)} 件 (★ focus {n_star} 件)"
        lines = "\n".join(f"- {h}" for h in hits[:max_lines])
        if len(hits) > max_lines:
            lines += f"\n- …ほか {len(hits) - max_lines} 件"
    else:
        head, lines = f"量子化関連の記述なし (本文 {total} 行)", ""
    body = (
        f"公開: {published:%Y-%m-%d %H:%M} JST / [リリースノート]({rel['html_url']})\n\n"
        f"**{head}**\n\n{lines}\n\n"
        "<sub>daily-release-notify が自動作成。次のリリースが出ると自動で close されます。</sub>"
    )
    # Power Automate (GitHub コネクタ → Teams「カードを投稿」) 用に Adaptive Card を埋め込む。
    # HTML コメントなので GitHub 上では見えない。本文に "--" が含まれても壊れないよう base64 にする
    card = build_card(repo, rel, cfg)["attachments"][0]["content"]
    b64 = base64.b64encode(json.dumps(card, ensure_ascii=False).encode()).decode()
    body += f"\n\n<!-- teams-card:{b64} -->"
    return title, body


def create_issue(title: str, body: str, assignee: str) -> tuple[int, int]:
    repo = os.environ["GITHUB_REPOSITORY"]
    status, res = http_json(
        f"https://api.github.com/repos/{repo}/issues",
        data={"title": title, "body": body, "assignees": [assignee]},
        token=os.environ.get("GITHUB_TOKEN"),
    )
    return status, (res or {}).get("number", 0)


def close_older_issues(watched_repo: str, keep_number: int) -> list[int]:
    """このジョブが作った同じ監視 repo の open Issue のうち、最新(keep_number)以外を close する"""
    repo = os.environ["GITHUB_REPOSITORY"]
    token = os.environ.get("GITHUB_TOKEN")
    prefix = f"[release] {watched_repo} "
    _, issues = http_json(
        f"https://api.github.com/repos/{repo}/issues?state=open&per_page=100&creator=github-actions%5Bbot%5D",
        token=token,
    )
    closed = []
    for it in issues or []:
        if "pull_request" in it or it["number"] == keep_number or not it["title"].startswith(prefix):
            continue
        http_json(
            f"https://api.github.com/repos/{repo}/issues/{it['number']}",
            data={"state": "closed", "state_reason": "completed"},
            token=token,
            method="PATCH",
        )
        closed.append(it["number"])
    return closed


def err_detail(e: Exception) -> str:
    """HTTPError なら応答本文(先頭 500 文字)も付ける。Power Automate はここに理由コードを返す"""
    msg = str(e)
    if hasattr(e, "read"):
        try:
            body = e.read().decode("utf-8", "replace").strip()
            if body:
                msg += " | " + body[:500]
        except Exception:  # noqa: BLE001
            pass
    return msg


def main() -> int:
    cfg = yaml.safe_load(CONFIG.read_text())
    webhook = os.environ.get("TEAMS_WEBHOOK_URL", "").strip().strip("'\"<>").strip()
    if webhook and not webhook.startswith("https://"):
        # secret はログでマスクされるので、中身ではなく形だけ出す
        print(
            f"[error] TEAMS_WEBHOOK_URL が https:// で始まっていません "
            f"(長さ {len(webhook)} 文字 / 先頭文字コード {ord(webhook[0])})。secret を登録し直してください",
            file=sys.stderr,
        )
        return 1
    test_mode = os.environ.get("TEST_MODE") == "1"
    mentions = parse_mentions(os.environ.get("TEAMS_MENTIONS", ""))
    assignee = os.environ.get("NOTIFY_ASSIGNEE", "").strip()  # 空なら Issue は作らない
    seen: dict[str, list[int]] = json.loads(SEEN_FILE.read_text()) if SEEN_FILE.exists() else {}
    now = dt.datetime.now(dt.timezone.utc)
    lookback = dt.timedelta(hours=float(cfg.get("lookback_hours", 36)))
    failures = 0

    for repo in cfg.get("repos", []):
        try:
            rels = [r for r in fetch_releases(repo) if not r.get("draft") and r.get("published_at")]
        except Exception as e:  # noqa: BLE001
            print(f"[error] {repo}: release 取得失敗: {err_detail(e)}", file=sys.stderr)
            failures += 1
            continue
        if not cfg.get("include_prereleases", True):
            rels = [r for r in rels if not r.get("prerelease")]
        rels.sort(key=lambda r: r["published_at"])

        if test_mode:
            targets = rels[-1:]
        else:
            known = set(seen.get(repo, []))
            first = repo not in seen
            targets = [
                r for r in rels
                if r["id"] not in known
                and (not first or dt.datetime.fromisoformat(r["published_at"].replace("Z", "+00:00")) >= now - lookback)
            ]
        print(f"[info] {repo}: 取得 {len(rels)} 件 / 通知対象 {[r['tag_name'] for r in targets]}")

        sent_ok = True
        for rel in targets:
            if assignee:
                try:
                    title, ibody = build_issue(repo, rel, cfg)
                    status, number = create_issue(title, ibody, assignee)
                    print(f"[info] issue #{number} created for {repo} {rel['tag_name']} (assignee {assignee}) -> HTTP {status}")
                    if number:
                        closed = close_older_issues(repo, number)
                        if closed:
                            print(f"[info] closed older issues for {repo}: {closed}")
                except Exception as e:  # noqa: BLE001
                    # Teams 側の重複投稿を避けるため、Issue 失敗では既読を止めない
                    print(f"[error] {repo} {rel['tag_name']}: Issue 作成失敗: {err_detail(e)}", file=sys.stderr)
                    failures += 1
            card = build_card(repo, rel, cfg, mentions)
            if not webhook:
                print(json.dumps(card, ensure_ascii=False, indent=2))
                continue
            try:
                status, _ = http_json(webhook, data=card)
                print(f"[info] posted {repo} {rel['tag_name']} -> HTTP {status}")
            except Exception as e:  # noqa: BLE001
                print(f"[error] {repo} {rel['tag_name']}: Teams 投稿失敗: {err_detail(e)}", file=sys.stderr)
                failures += 1
                sent_ok = False
        if not test_mode and sent_ok:
            # 投稿に失敗した repo は既読にしない(翌日再送)
            seen[repo] = sorted({*seen.get(repo, []), *(r["id"] for r in rels)})[-100:]

    SEEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    SEEN_FILE.write_text(json.dumps(seen, indent=1))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
