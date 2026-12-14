#!/usr/bin/env python3
"""日次リリースチェック → Teams 投稿.

state/daily-watch.yml の repo の GitHub Releases を見て、未通知のリリースがあれば
Teams Workflows の webhook (「webhook アラートをチャットに送る」テンプレート) に
Adaptive Card として POST する。

環境変数:
  TEAMS_WEBHOOK_URL  Workflows の受信 URL。未設定なら送らずにカード JSON を表示 (dry run)
  GITHUB_TOKEN       API レート制限緩和用 (Actions では自動で渡す)
  SEEN_FILE          既読 ID の保存先 (default: .daily-cache/seen.json)
  TEST_MODE          "1" なら既読に関係なく各 repo の最新リリースを1件送る。既読は更新しない
  RELEASES_FIXTURE   テスト用: API の代わりに読む JSON ファイル ({"owner/repo": [release, ...]})
"""
from __future__ import annotations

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


def http_json(url: str, data: dict | None = None, token: str | None = None):
    headers = {"User-Agent": "quant-watch-daily", "Accept": "application/vnd.github+json"}
    body = None
    if data is not None:
        headers = {"Content-Type": "application/json"}
        body = json.dumps(data).encode()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if body else "GET")
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        return resp.status, (json.loads(raw) if raw and data is None else None)


def fetch_releases(repo: str) -> list[dict]:
    fixture = os.environ.get("RELEASES_FIXTURE")
    if fixture:
        return json.loads(pathlib.Path(fixture).read_text()).get(repo, [])
    _, rel = http_json(
        f"https://api.github.com/repos/{repo}/releases?per_page=15",
        token=os.environ.get("GITHUB_TOKEN"),
    )
    return rel


def clean_line(line: str) -> str:
    s = line.strip()
    if s.startswith("|"):  # markdown 表の行 -> "セル / セル"
        s = " / ".join(c.strip() for c in s.strip("|").split("|") if c.strip())
    s = s.lstrip("-*• ").strip().replace("**", "")
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)  # [text](url) -> text
    s = re.sub(r"\s+by @[\w.-]+(\[bot\])?", "", s)  # by @user
    s = re.sub(r"\s+in https://github\.com/[^/]+/[^/]+/pull/(\d+)", r" (#\1)", s)
    s = re.sub(r"https://github\.com/[^/]+/[^/]+/pull/(\d+)", r"#\1", s)
    s = re.sub(r"@([\w.-]+)", r"\1", s)  # Teams 上でメンションに見えないように
    return s[:220] + ("…" if len(s) > 220 else "")


def extract(body: str, cfg: dict) -> tuple[list[str], int]:
    kw = re.compile("|".join(cfg.get("keywords", [])), re.I)
    hi = re.compile("|".join(cfg.get("highlight", [])), re.I) if cfg.get("highlight") else None
    ex = re.compile("|".join(cfg.get("exclude", [])), re.I) if cfg.get("exclude") else None
    lines = [l for l in (body or "").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    stars, normal = [], []
    for l in lines:
        if ex and ex.search(l):
            continue
        if hi and hi.search(l):
            stars.append("★ " + clean_line(l))
        elif kw.search(l):
            normal.append(clean_line(l))
    seen, out = set(), []
    for l in stars + normal:
        if l not in seen:
            seen.add(l)
            out.append(l)
    return out, len(lines)


def build_card(repo: str, rel: dict, cfg: dict) -> dict:
    hits, total = extract(rel.get("body") or "", cfg)
    max_lines = int(cfg.get("max_lines", 20))
    published = dt.datetime.fromisoformat(rel["published_at"].replace("Z", "+00:00")).astimezone(JST)
    tag = rel["tag_name"]
    title = f"{repo} {tag}" + ("  (pre-release)" if rel.get("prerelease") else "")
    body = [
        {"type": "TextBlock", "text": f"🚀 {title}", "weight": "Bolder", "size": "Medium", "wrap": True},
        {"type": "TextBlock", "text": f"公開: {published:%Y-%m-%d %H:%M} JST", "isSubtle": True, "spacing": "None", "wrap": True},
    ]
    if hits:
        shown = hits[:max_lines]
        more = f" (表示は先頭 {len(shown)} 行)" if len(hits) > len(shown) else ""
        body.append({"type": "TextBlock", "text": f"量子化関連 {len(hits)} 行 / 本文 {total} 行{more}", "weight": "Bolder", "wrap": True})
        body += [{"type": "TextBlock", "text": "・" + h, "wrap": True, "spacing": "None"} for h in shown]
    else:
        body.append({"type": "TextBlock", "text": f"量子化関連の記述なし (本文 {total} 行)", "wrap": True})
    return {
        "type": "message",
        "attachments": [{
            "contentType": "application/vnd.microsoft.card.adaptive",
            "contentUrl": None,
            "content": {
                "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
                "type": "AdaptiveCard",
                "version": "1.4",
                "msteams": {"width": "Full"},
                "body": body,
                "actions": [{"type": "Action.OpenUrl", "title": "リリースノートを開く", "url": rel["html_url"]}],
            },
        }],
    }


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
    seen: dict[str, list[int]] = json.loads(SEEN_FILE.read_text()) if SEEN_FILE.exists() else {}
    now = dt.datetime.now(dt.timezone.utc)
    lookback = dt.timedelta(hours=float(cfg.get("lookback_hours", 36)))
    failures = 0

    for repo in cfg.get("repos", []):
        try:
            rels = [r for r in fetch_releases(repo) if not r.get("draft") and r.get("published_at")]
        except Exception as e:  # noqa: BLE001
            print(f"[error] {repo}: release 取得失敗: {e}", file=sys.stderr)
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
            card = build_card(repo, rel, cfg)
            if not webhook:
                print(json.dumps(card, ensure_ascii=False, indent=2))
                continue
            try:
                status, _ = http_json(webhook, data=card)
                print(f"[info] posted {repo} {rel['tag_name']} -> HTTP {status}")
            except Exception as e:  # noqa: BLE001
                print(f"[error] {repo} {rel['tag_name']}: Teams 投稿失敗: {e}", file=sys.stderr)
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
