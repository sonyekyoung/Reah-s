# ✝ Reah-s: 복음화를 위한 나만의 Claude 스킬

복음화발전소(치우치유TV)의 영상 사역과 신앙 콘텐츠 제작을 돕는 Claude 스킬 모음입니다.
GitHub의 인기 스킬들을 조사해서 찾은 공식([조사 결과](docs/스킬-공식-조사.md))을 바탕으로 만들었습니다.

## 스킬이 뭔가요?

Claude에게 주는 **업무 설명서**입니다. 이 저장소를 선택하고 Claude Code 세션을 시작하면, Claude가 아래 스킬들을 자동으로 읽고 필요할 때 꺼내 씁니다. 따로 부를 필요 없이 "쇼츠로 잘라 줘", "이번 달 콘텐츠 계획 세워 줘"처럼 평소처럼 말하시면 됩니다.

## 스킬 목록

| 스킬 | 하는 일 | 이렇게 말해 보세요 |
|---|---|---|
| 🏛 [bokeum-foundation](.claude/skills/bokeum-foundation/SKILL.md) | 채널 정체성, 가톨릭 용어 기준 (다른 모든 스킬이 먼저 읽는 기초) | (자동으로 쓰임) |
| 🎬 [faith-shorts-maker](.claude/skills/faith-shorts-maker/SKILL.md) | 긴 대본을 60초 쇼츠 여러 편으로 | "이 대본 쇼츠로 잘라 줘" |
| 📺 [youtube-package](.claude/skills/youtube-package/SKILL.md) | 제목, 썸네일 문구, 설명란, 해시태그 | "업로드 준비해 줘" |
| 📅 [liturgical-planner](.claude/skills/liturgical-planner/SKILL.md) | 전례력에 맞춘 월간 콘텐츠 기획표 | "사순 시기 영상 계획 세워 줘" |
| 📖 [daily-word-card](.claude/skills/daily-word-card/SKILL.md) | 오늘의 말씀 묵상 카드와 카톡 나눔 글 | "오늘의 말씀 카드 만들어 줘" |
| ✅ [faith-proofreader](.claude/skills/faith-proofreader/SKILL.md) | 교리, 용어, 성경 인용, AI 티 점검 | "올리기 전에 검토해 줘" |
| 💬 [pastoral-comment-reply](.claude/skills/pastoral-comment-reply/SKILL.md) | 유튜브 댓글 답글 초안 | "이 댓글들 답글 써 줘" |
| 🧭 [easy-maker-guide](.claude/skills/easy-maker-guide/SKILL.md) | 코딩 몰라도 프로그램 만들기를 쉽게 안내 | "묵주기도 앱 만들어 줘" |

## 함께 쓰면 좋은 순서

```
전례력 기획 → 대본 작성(chiwoo-faith-tips-style) → 검수 → 업로드 꾸러미 → 쇼츠 → 말씀 카드 → 댓글 답글
liturgical-planner → faith-proofreader → youtube-package → faith-shorts-maker → daily-word-card → pastoral-comment-reply
```

## 모든 스킬이 지키는 약속

- 성경 구절, 교황님 말씀, 체험담을 **지어내지 않습니다.** 모르면 "확인 필요"로 표시합니다.
- 가톨릭 용어(하느님, 가톨릭 『성경』 번역 등)를 지킵니다.
- 결과물은 언제나 **초안**입니다. 올리기 전에 꼭 읽어 보세요.
