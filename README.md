<img src="assets/icon.svg" width="64" height="64" alt="">

# 仕事の文書と論文を明快に書く

Claude Code と Codex で使える日本語の文章作成スキルです。必要な成果物に合わせて、各スキルを単独で使えます。

![メモから構成表を作るなら suji-plan、構成表から本文を書くなら suji-write、原稿の論理を点検するなら suji-review。各工程は単独で使え、複数工程は suji-workflow にまとめて依頼できる。](assets/choose-a-skill.svg)

| 欲しいもの | スキル | 依頼例 |
|---|---|---|
| 構成表 | [suji-plan](skills/suji-plan/SKILL.md) | 会議メモから部長向け報告の骨子を作って |
| 本文・修正稿 | [suji-write](skills/suji-write/SKILL.md) | この骨子から報告書を書いて |
| 論理上の指摘 | [suji-review](skills/suji-review/SKILL.md) | 結論が調査結果から導けるか点検して |

構成・執筆・査読をまとめて頼むときは [suji-workflow](skills/suji-workflow/SKILL.md) を使います。

## インストール

Node.js 22.20 以上と npm を用意します。次のコマンドで GitHub からインストールできます。

```sh
npx skills add 53able/suji -g
```

`-g` を付けると、ユーザー単位でインストールされ、どのプロジェクトでも使えます。

選択画面が表示されたら、`suji-` で始まる4つのスキルと、利用するエージェント（Claude Code、Codex、または両方）を選んでください。エージェント内のターミナルでは、実行中のエージェントだけが自動で選ばれることがあります。

## 使い方

新しいセッションで、Claude Code では `/`、Codex では `$` に続けて表のスキル名を入力します。複数工程をまとめて依頼するなら、Claude Code では `/suji-workflow`、Codex では `$suji-workflow` と入力します。たとえば「このメモから部長向けの報告書を作り、結論が調査結果から導けるか点検して」と頼めます。

![メモから報告書を作って点検する → 構成 → 執筆 → 査読。原稿を点検して直す → 査読 → 修正 → 再確認。](assets/combine-skills.svg)

**Claude Code**

```text
/suji-write 以下のメモを部長宛の依頼メールにしてください。
東店の試行を1か月延長したい。費用は月3万円。木曜までに可否を回答してほしい。
```

**Codex**

```text
$suji-write 次の原稿を論文の結果と考察に分けて推敲してください。
導入前後で平均待ち時間が12分から9分に減った。対照群はない。導入の効果だと思われる。
```

## 開発と検証

各スキルの `SKILL.md` に共通の指示を、`agents/openai.yaml` に Codex の表示名と入力例を記載しています。

macOS または Linux で [uv](https://docs.astral.sh/uv/) と Node.js・npm を用意し、次のコマンドを実行します。一時プロジェクトに4つのスキルを導入し、Claude Code と Codex の各導入先でファイルを配布元と照合します。初回は npm から CLI を取得します。

```sh
uv run scripts/test_install.py
```

## ライセンス

[MIT License](LICENSE)

Created in [T3 Code](https://t3.codes).
