# Changelog

このリポジトリの plugin の変更を記録する。書式は [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) に従う。

## [Unreleased]

## [0.1.2] - 2026-12-02

### linter

- **feat**: テスト・例示に使ってよい予約語 9 語（人名 `テスト太郎`・`テスト花子`・`Test Taro`、会社名 `テスト商事`・`ほげ商事`・`Example Corp`、リソース名 `example-bucket`・`example-queue`・`example-db`）を、判定で通すようにした。値の全体が語と完全に一致するものだけが対象で、値の末尾の `.` 1 つは除いて比べる（#1）。
- **feat**: テスト・例示の値の書き方を案内する SKILL `guide-sample-value`（`/linter:guide-sample-value`）を追加した。予約語の表・書き方の規律・予約語への置き換えの助言・実在の認証情報の失効と再発行の案内を載せる。助言だけを行い、検出・判定・書き換えはしない（#1）。
- **fix**: パスワードの位置に書いた予約語（`password = "example-db"` など）が、不合格の種別（`secret_assignment`・`password_prose`・`connection_string`）の判定が先に効いて不合格になっていた。予約語の通過を、機密の名前リスト（先に効く）以外の判定より先に置いた。機密の名前リストに載せた語は、予約語でも不合格のままである。文書用の予約値（`example.com` など）は、パターンで一致して本物のパスワードを通すため、順序を変えていない（#1）。
- **changed**: 規範文書 `sensitive_information_spec.md` の §7.1・§7.3 に、予約語の通過を定めた。

### marketplace

- **chore**: linter 0.1.2 のリリースに伴い marketplace バージョンをバンプ

## [0.1.1] - 2026-10-27

### linter

- **fix**: 文字列中の `\n`（バックスラッシュと n の 2 文字）を、`secret_assignment` の値に含めていたため、`dummy-placeholder\n` のような値が placeholder として除外されず、不合格になっていた。値を `\n` の手前で終えるようにした（#2）。
- **fix**: `secret-reader` が `ai_add.py` を 1 つの Bash コマンドに並べて実行すると、拒否の結果を読んでから立て直せず、拒否が 2 回続いて AI 検出が実行不能になっていた。Agent の定義に、`ai_add.py` を Bash の 1 回の実行につき 1 件だけ呼ぶことを明記した（#3）。
- **changed**: plugin のマニフェスト（`plugin.json`・`marketplace.json`）の作者・所有者の名義を `moons` に改め、`$schema` を除いた。

### marketplace

- **chore**: linter 0.1.1 のリリースに伴い marketplace バージョンをバンプ

## [0.1.0] - 2026-10-20

### linter

- **feat**: `secret-linter` SKILL（`/linter:secret-linter`）を、forge プラグインから独立した plugin として切り出した。機密情報が Git・GitHub など外部へ出る前に検査し、合格 / 不合格 / 検査を実行できなかった、を返す。
- **feat**: `secret-reader` Agent（`linter:secret-reader`）を同梱した。形式を持たない混入を、本文を読んで候補として報告する（合否は決めない）。
- **feat**: 規範文書 `sensitive_information_spec.md`（機密の定義・重大度カタログの SoT）を同梱した。
- **changed**: プロジェクトの許可リストの置き場を `.forge/secret_allowlist.yaml` から `.secret-linter/allowlist.yaml` に改めた。forge 版からの移行では、ファイルを移して名前を改める。
- **changed**: 作業領域の接頭辞を `forge-secret-linter-` から `secret-linter-` に改めた。
