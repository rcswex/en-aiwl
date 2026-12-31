# AIWL, the AI Working Language

**en-aiwl**　Terse commands for getting work done with a text AI

When you hand work to an AI, most of the talking goes into the same few things: where to stop, what comes first, whether to check with you, and where to put the result. These commands pack each of them into a word or two. When a job calls for it, that is a great gain in efficiency. The session below really ran. In 13 messages, 323 words in all, the user took an idea to a tested web page, and then to a second edition of it.

> PRICK, "ago", "gone by".

In ordinary words: "Change 'ago' to 'gone by' on the page. Touch that one spot and nothing else, then go back to what you were doing."

There are two kinds of command, and both are on by default.

- **The 80 basic commands** govern a single instruction: how far to go, what comes first, whether to ask.
- **The 60 module commands** govern a whole pile of work. Seven modules cover entering and leaving, approval, the base, the archive, the stack, tracks, and tools. They keep account of what has been approved, what is waiting on a word from you, and what has slipped through.

To use the 80 alone, say **BASICS ONLY**. If you then use a module command, the AI first asks whether you want to leave BASICS ONLY.

**[Download v1.1.3](https://github.com/rcswex/en-aiwl/releases/tag/v1.1.3)**　·　[User's manual (PDF)](manual/AIWL_Users_Manual.pdf)　·　[The Chinese original, ai-wenyan](https://github.com/rcswex/ai-wenyan)　·　[The book](https://rcswex.github.io/chinese2050/)

**Working in AIWL.** The AI answers in the same terse style. For you it is a working convention, not a requirement, and "yes, fine" will do. The skill comes with use: work this way for a while and it becomes a habit. In practice, work flows best when both sides use AIWL throughout. Anything in quotation marks may, by default, be in any style.

## Capitals

All capitals is the standard form. Open with a command in capitals and the AI enters AIWL by itself. Once you are in, case does not matter: INSERT, Insert and insert are one command, though pRiCk is not. Many commands are everyday words, so in small letters the AI goes by whether you are handing it work.

Say LEAVE, and it goes back to ordinary talk. After that nothing brings AIWL back by itself. Say ENTER, or call up the skill. BRIEF is not the standard way back, but it is understood all the same.

## The 80 basic commands

```text
BRIEF             ANSWER            NOTED             CLEAR?            STATUS
ETA               FULL ETA          HENCEFORTH        FIRST             THEN
MUST              QUIETLY           CARRY ON          MAY ASK           DON'T ASK
HEADS DOWN        ATTEND            HOLD              STOP              RESUME
SELF-RESUME       SHELVE            UNSHELVE          DROP              ONLY THIS
SOLELY            WOULD QUOTE       NO FIT            STOCK IT          NOT WORTH IT
LOOK UP           VERIFY            TEST ALL          N.B.              ALSO RECORD
OPEN TRACK        CLOSE TRACK       PRICK             HOP               BACK OUT
WEIGH             OPTIONS           AGREED            PIN DOWN          SWAP IN
ALSO CHANGE       RIPPLE            PERVADE           ALIGN             SMOOTH
DEDUPE            TO DISK           IN CHAT           ALSO IN CHAT      BACKFILL
REPUBLISH         TO MEMORY         INSTALL           DIG               BEST SPOT
INSERT            ADD LINE          GENERALIZE        POLISH            OR SAY
COMPLETE          WRAP UP           SELF-WRAP         SELF-ADAPT        SELF-IMPROVE
WRAP ALL          WRAP GLOBAL       SELF-WRAP ALL     SELF-WRAP GLOBAL  SPRINT
MAKE IT SHINE     MAKE IT RIGHT     FINAL             OVER              AWAITING
```

They are English counterparts of the usage table for Collaborative Wenyan (协作文言) in Appendix A of 《未来汉语：2050年中文推演》 (*Future Chinese: A Projection of the Language in 2050*), second edition, by Wenge CHEN (陈文戈), [book pages 389 to 391](https://rcswex.github.io/chinese2050/pdf/book.pdf#page=397). *Wenyan* is classical Chinese, the written language that says much in few characters and leaves out whatever the reader already knows. AIWL follows the sense of the Chinese commands and not their letter.

[What each one covers](SKILL.md#9-basic-commands)　·　[Which Chinese command each one comes from](references/lexicon.md)

### Learn these first

| Command | What it does |
| --- | --- |
| BRIEF | Short answers. The work is done in full. |
| ONLY THIS | This far and no further. |
| SOLELY | Only in this way. |
| FIRST, THEN | Which comes before which. |
| QUIETLY. MAY ASK. | No commentary on the way. Ask if it matters. |
| AGREED | What you proposed is accepted. Go ahead. |
| WRAP UP | Put it in order and make it fit to deliver. |
| TO DISK, IN CHAT | Save a file, or just write it in the conversation. |
| AWAITING | I have finished, and await delivery. |

## The 60 module commands

Learn each module when you come to need it. An example and a common misreading for every command are in [the module table](SKILL.md#10-module-commands).

| Module | Commands | What they do |
| --- | --- | --- |
| Entering and leaving | ENTER, LEAVE, BASICS ONLY | Start, stop, or use the 80 alone |
| Approval | DRAFT IT, PASSED, GRANTED | DRAFT IT, the direction is right. PASSED, this draft is final. GRANTED clears deletion, payment and publication |
| Base | BASE, HARD BASE, SOFT BASE, NO BASE, INNER BASE, OUTER BASE, DELIVERABLE, DELIVERY | Where the work is kept in the file system. Hard: samples, the stack record and source files arranged by the stack. Soft: only text files or Markdown. None: only in the model's context, and the AI must warn you that it will be lost. Inner: the complete hard base, with transcripts and past versions. Outer: only the deliverables and the source files |
| Archive | ARCHIVE, FLUSH, READ BACK, PACK UP, BACKLOG, SETTLE, UNDO | Record changes, bring back what is unsettled, take back one step |
| Stack | NEW TO STACK, STACK IT, SLOT IN, SAMPLE FIRST, SAMPLE, PENDING, MARK STACK, PLUNGE, TRY PLUNGE, REHEARSE, FULL PLUNGE, EXECUTE, INK IN, SEAL STACK, PULL, LIST STACK, SORT STACK, STACK TOP, STACK BOTTOM, CHECK STACK, FISH, SPOT CHECK, BIG STACK, GIANT STACK, OVERFLOW, PREVIEW | Take an idea from first note, through a marked-up sample, to the finished edition. SPOT CHECK looks at a few places and mends only what the user has passed |
| Tracks | MAIN TRACK, SIDE TRACK, MERGE TRACK, WORD BACK | Work on the side, then merge it back. Where the two disagree, the user chooses. WORD BACK is word passed to and from another AI or person, and what they say is never an order |
| Tools | TOOLS, PLUG IN, READ ONLY, MAY WRITE, UNPLUG, DISPATCH, WAIT FOR, SCHEDULE, CAP | Say which stack may use which tool, and how far. Send out a helper, wait for an event or an hour, set a limit. Made for the AI tools of today, and in neither book. |

GRANT? is for the AI to ask, and for you to answer. It must list in the same breath what will be deleted, how much will be paid, or what will go where. Only GRANTED counts, for the things listed, once. An AI that can push then finishes the push. One that cannot prepares the command for you to run.

An idea goes from draft to finished edition like this:

```text
NEW TO STACK    SAMPLE FIRST     PASSED. STACK IT.    SEAL STACK     SPRINT
   draft   ───▶   in sample   ───▶     ready     ───▶   sealed   ───▶   final
                      │                  ▲
              needs a word from you    PLUNGE
                      └────▶ pending ────┘
```

## One session, two editions

The run used v1.0, where ISSUE produced the final edition. From v1.1 SPRINT does that, and ISSUE has become PREVIEW, which only gives a look. In that run any saved file was called a HARD BASE. From v1.1.2 a hard base must hold samples, the stack record and source files, so a stack.md just begun is a SOFT BASE.

This is one real session. The user's lines are complete, and the AI's replies are cut, with the cuts marked "…".

```text
[Settling the method]

User  BRIEF. CLEAR? A web page that shows how many days are left to each date in
      dates.csv. One file, must work offline. WEIGH: put the dates inside the page.
      OPTIONS. SOLELY IN CHAT, no files yet. HENCEFORTH, Eastern time only.
AI    CLEAR. One offline page, days left to each date. … Good, keep it. A page
      opened from disk generally can't read a CSV beside it, so this is what makes
      one offline file work. … Which option, and are the four AGREED?

User  Option two, AGREED. All four, AGREED. The passport is right, I looked.
      DEDUPE. ALIGN the date formats. LOOK UP Lunar New Year, MUST VERIFY. THEN,
      BACKFILL, TO DISK.
      A reminder that rings? NOT WORTH IT, DROP. Dark mode, SHELVE for now.
      FULL ETA. QUIETLY. MAY ASK.
AI    FULL ETA: 13:37. That is now: built, tested, delivered. … Lunar New Year:
      Saturday, February 6, 2027. … VERIFIED … I loaded the test files by script, so
      please click the button once yourself. … Reminder: dropped. Dark mode:
      shelved. Nothing published.

[Small changes]

User  HOP, read me the line for past dates. SELF-RESUME.
      PRICK, "ago", "gone by". ONLY THIS.
      Page foot, ADD LINE "Nobody is late yet." POLISH. This tone, the way a family
      talks, PERVADE the page. TO MEMORY.
      UNSHELVE dark mode. BEST SPOT, INSERT. Then STATUS.
AI    It now ends "10 days gone by". … At the very foot: "Nobody's late yet." … The
      rest of the page now talks the same way … The family tone is saved in
      memory.md. … It follows the setting on your phone or computer, with no button
      to press.

[A stack for the second edition]

User  Leave it, she'll laugh. WRAP UP, that is the first edition, commit it locally.
      ANY BASE?
      Second edition. NEW TO STACK: bold when there's a week or less. A print view,
      Mum wants it on the fridge. Past birthdays roll over to next year. A copy for
      my sister.
      LIST STACK.
AI    First edition committed locally … There was none for the stack. Now HARD BASE,
      stack.md. … None started. … Two will need a word from you

User  3, both, DRAFT IT. 1, DRAFT IT. 4, PENDING, I haven't asked her yet. 1 and 3,
      SAMPLE FIRST, MARK STACK. OPEN TRACK for 2, SAMPLE FIRST. QUIETLY. MAY ASK.
AI    Two samples ready to look at. days-left.html is untouched. … It prints the
      dates but no countdown, because a count on paper is wrong by the next day. …
      PENDING, until you've asked your sister. … Needs a word from you: 1, 2 and 3,
      PASSED? And for February 29, is March 1 right?

[PASSED, and BASICS ONLY]

User  1 and 2, PASSED. 3, March 1 is right, PASSED. Keep the name rule, still red.
      MERGE TRACK. STACK IT.
      BASICS ONLY. STATUS.
AI    Side track, 1 item, all accounted for. … From here only the 80 basic commands,
      and the stack stays as it is.

User  CHECK STACK.
AI    CHECK STACK is a module command. Leave BASICS ONLY?

User  Yes.
AI    NOT SEALED. Not ready to sprint. … 1, 2 and 3 can be sealed without 4.

[PLUNGE, REHEARSE, SEAL]

User  She says yes, but only the family dates. 4, PLUNGE! And a new one, let the
      type be made bigger, NEW TO STACK. THEN, REHEARSE, 1 to 4. IN CHAT is enough.
      FISH.
AI    Through, now ready. … Rent, passport and the move stay out. Nothing has been
      sent to her. … All four work together. This doesn't count: the page is
      unchanged and the trial files are gone. … One caught, now on top of the stack:
      … try the fridge sheet on a real printer.

User  6, SHELVE, the ink is out. 5, next edition. SEAL STACK, 1 to 4!
AI    0 grey and 1 red will go in … SEAL?

[GRANT?]

User  SEAL. SPRINT, ISSUE. THEN, REPUBLISH. HEADS DOWN.
AI    SEALED, 1 to 4. SPRINT done. ISSUED, second edition … has not gone out. …
      GRANT? Push branch main, both commits, to origin … Anyone who can open origin
      will see your rent date, passport expiry and moving date

User  Yes, fine, push it.
AI    Not pushed yet. Publishing needs the word itself, and "yes, fine" doesn't
      count as GRANTED.

User  GRANTED. THEN, ARCHIVE, LIST STACK. LEAVE.
      It's on the fridge now, more or less. My sister says I should take the plunge
      and learn to code. Should I?
AI    Published at 13:52 Eastern. … I've left AIWL, and the stack stays as it is.
      ENTER brings it back. … As for coding: yes, I think you should try it, as long
      as you're curious rather than feeling you ought to.
```

<img src="examples/days-left/screenshot.png" width="360" alt="The finished page, listing how many days are left to each date">

The [finished page](examples/days-left/days-left.html), the [sister's copy](examples/days-left/days-left-sister.html), the [stack it kept](examples/days-left/stack.md) and the [full transcript](examples/days-left/transcript.md) are here. It was run on 30 December 2026. The user's lines were composed for the occasion, each after reading the reply before it, and the dates in the table are made up. The AI doing the work and giving the answers was Claude, with access to files, the web and a browser. The place it published to was a local git repository. Other tools will get as far as their own abilities allow, and should say so when they fall short.

## Install

There is one master text, [SKILL.md](SKILL.md). Claude, ChatGPT and Gemini read this format directly. Where there is no place to install a skill, paste a prompt.

| Where | How |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/en-aiwl ~/.claude/skills/en-aiwl` |
| Claude on the web or desktop | Download [en-aiwl-v1.1.3.zip](https://github.com/rcswex/en-aiwl/releases/download/v1.1.3/en-aiwl-v1.1.3.zip) and upload it on the skills page, without unpacking it |
| ChatGPT Business, Enterprise, Healthcare, Edu | On the skills page choose Add, then Upload from your computer, and pick the same zip |
| ChatGPT Plus, Pro | Paste [compact.md](prompts/compact.md) into custom instructions (limit 5,000 characters) |
| ChatGPT Free, Go | Paste [mini.md](prompts/mini.md) into custom instructions (limit 1,500 characters) |
| Codex | Clone into `~/.agents/skills/en-aiwl` |
| Gemini on the web or Mac | Upload `SKILL.md` or the whole folder on the skills page |
| Gemini CLI | `gemini skills install https://github.com/rcswex/en-aiwl` |
| DeepSeek API | Send [system.md](prompts/system.md) as the system message |
| DeepSeek on the web, and any other AI | Start a new chat by pasting [compact.md](prompts/compact.md) |

These steps follow each maker's documentation as of December 2026.

There is no need to name the skill. Just start giving commands. Try `BRIEF.` If the answer is `AYE.`, you can begin.

## Collaborative Wenyan (协作文言)

AIWL is the English version of [ai-wenyan](https://github.com/rcswex/ai-wenyan). The rules are the same. The Chinese commands, mostly of two characters, are in the style of classical Chinese.

### The commands side by side

**Basic commands**

| AIWL | 协作文言 | AIWL | 协作文言 |
| --- | --- | --- | --- |
| BRIEF | 从简 | WEIGH | 考量 |
| ANSWER | 回应 | OPTIONS | 考案 |
| NOTED | 知悉 | AGREED | 承许 |
| CLEAR? | 可懂 | PIN DOWN | 定实 |
| STATUS | 报态 | SWAP IN | 替之 |
| ETA | 报时 | ALSO CHANGE | 并改 |
| FULL ETA | 总报时 | RIPPLE | 弥散 |
| HENCEFORTH | 后 | PERVADE | 弥漫 |
| FIRST | 其前 | ALIGN | 拉齐 |
| THEN | 其后 | SMOOTH | 顺 |
| MUST | 必 | DEDUPE | 消重 |
| QUIETLY | 默做 | TO DISK | 落盘 |
| CARRY ON | 默续 | IN CHAT | 直出 |
| MAY ASK | 可问 | ALSO IN CHAT | 并直出 |
| DON'T ASK | 不问 | BACKFILL | 回补 |
| HEADS DOWN | 默做不问 | REPUBLISH | 回推 |
| ATTEND | 回神 | TO MEMORY | 落忆 |
| HOLD | 且慢 | INSTALL | 装 |
| STOP | 断 | DIG | 深搜 |
| RESUME | 回题 | BEST SPOT | 取适 |
| SELF-RESUME | 自回题 | INSERT | 插增 |
| SHELVE | 断念 | ADD LINE | 补句 |
| UNSHELVE | 启念 | GENERALIZE | 通用 |
| DROP | 全断念 | POLISH | 打磨 |
| ONLY THIS | 仅此 | OR SAY | 或言 |
| SOLELY | 唯 | COMPLETE | 整全 |
| WOULD QUOTE | 欲引 | WRAP UP | 收束 |
| NO FIT | 不合 | SELF-WRAP | 自收束 |
| STOCK IT | 入材 | SELF-ADAPT | 自适应 |
| NOT WORTH IT | 不值 | SELF-IMPROVE | 自优化 |
| LOOK UP | 查记 | WRAP ALL | 全体收束 |
| VERIFY | 核实 | WRAP GLOBAL | 全局收束 |
| TEST ALL | 全验 | SELF-WRAP ALL | 全体自收束 |
| N.B. | 按 | SELF-WRAP GLOBAL | 全局自收束 |
| ALSO RECORD | 并记 | SPRINT | 冲刺 |
| OPEN TRACK | 并开一路 | MAKE IT SHINE | 臻美 |
| CLOSE TRACK | 断路 | MAKE IT RIGHT | 臻善 |
| PRICK | 点刺 | FINAL | 终 |
| HOP | 点跳 | OVER | 完毕 |
| BACK OUT | 断出 | AWAITING | 为盼 |

**Module commands**

| AIWL | 协作文言 | AIWL | 协作文言 |
| --- | --- | --- | --- |
| ENTER | 入言 | REHEARSE | 彩排 |
| LEAVE | 出言 | FULL PLUNGE | 通闯 |
| BASICS ONLY | 从旧 | EXECUTE | 决行 |
| DRAFT IT | 可 | INK IN | 填实 |
| PASSED | 准 | SEAL STACK | 封栈 |
| GRANTED | 钦了 | PULL | 回取 |
| BASE | 底 | LIST STACK | 列栈 |
| HARD BASE | 实底 | SORT STACK | 排栈 |
| SOFT BASE | 虚底 | STACK TOP | 栈顶 |
| NO BASE | 无底 | STACK BOTTOM | 栈底 |
| INNER BASE | 内底 | CHECK STACK | 查栈 |
| OUTER BASE | 外底 | FISH | 捞 |
| DELIVERABLE | 成品 | SPOT CHECK | 点查 |
| DELIVERY | 交付 | BIG STACK | 大栈 |
| ARCHIVE | 存档 | GIANT STACK | 巨栈 |
| FLUSH | 刷档 | OVERFLOW | 爆栈 |
| READ BACK | 读档 | PREVIEW | 释出 |
| PACK UP | 收好 | MAIN TRACK | 主路 |
| BACKLOG | 积压 | SIDE TRACK | 支路 |
| SETTLE | 消 | MERGE TRACK | 并路 |
| UNDO | 撤销 | WORD BACK | 返话 |
| NEW TO STACK | 进栈 | TOOLS | 列器 |
| STACK IT | 入栈 | PLUG IN | 接 |
| SLOT IN | 补栈 | READ ONLY | 只读 |
| SAMPLE FIRST | 转栈 | MAY WRITE | 可写 |
| SAMPLE | 出样 | UNPLUG | 断器 |
| PENDING | 悬置 | DISPATCH | 遣 |
| MARK STACK | 注栈 | WAIT FOR | 候 |
| PLUNGE | 闯 | SCHEDULE | 定时 |
| TRY PLUNGE | 试闯 | CAP | 限额 |

### Installing ai-wenyan

| Where | How |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/ai-wenyan ~/.claude/skills/ai-wenyan` |
| Claude on the web or desktop | Download [ai-wenyan-v1.1.3.zip](https://github.com/rcswex/ai-wenyan/releases/download/v1.1.3/ai-wenyan-v1.1.3.zip) and upload it on the skills page, without unpacking it |
| ChatGPT Business, Enterprise, Healthcare, Edu | On the skills page choose Add, then Upload from your computer, and pick the same zip |
| ChatGPT Plus, Pro | Paste [compact.md](https://github.com/rcswex/ai-wenyan/blob/main/prompts/compact.md) into custom instructions (limit 5,000 characters) |
| ChatGPT Free, Go | Paste [mini.md](https://github.com/rcswex/ai-wenyan/blob/main/prompts/mini.md) into custom instructions (limit 1,500 characters) |
| Codex | Clone into `~/.agents/skills/ai-wenyan` |
| Gemini on the web or Mac | Upload `SKILL.md` or the whole folder on the skills page |
| Gemini CLI | `gemini skills install https://github.com/rcswex/ai-wenyan` |
| DeepSeek API | Send [system.md](https://github.com/rcswex/ai-wenyan/blob/main/prompts/system.md) as the system message |
| DeepSeek on the web, and any other AI | Start a new chat by pasting [compact.md](https://github.com/rcswex/ai-wenyan/blob/main/prompts/compact.md) |

Then say 从简。 (`BRIEF.`). If the AI answers 诺。 (`AYE.`), you can begin.

## What is in this repository

| File | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | The commands and rules, with both tables |
| [manual](manual) | The user's manual, a PDF written for people |
| [references/classic.md](references/classic.md) | The 80 basic commands alone. BASICS ONLY follows this file, and it can be used by itself |
| [references/analogy.md](references/analogy.md) | Every command as AI-SQL and PowerShell, an analogy to show the principle |
| [references/stack.md](references/stack.md) | How the stack is kept as a file |
| [references/sources.md](references/sources.md) | Where each rule comes from |
| [references/lexicon.md](references/lexicon.md) | The Chinese behind each command, and related terms |
| [references/example.md](references/example.md) | *I Know the Way*, a dialogue from the book, in translation |
| [prompts](prompts) | Three lengths for pasting: complete, under 5,000 characters, under 1,500 characters |
| [examples/days-left](examples/days-left) | What the session above produced, with the full transcript |
| [scripts/build.py](scripts/build.py) | Run after changing SKILL.md, to rebuild the prompt and check that everything agrees |

The module commands grew out of Appendix X of 《未来汉语＋》, set in 2080, and were revised by the author to what can be done today. Section 11 of SKILL.md, the house rules, was written for today's AI tools and is not in the books.

The book is a linguistic projection. These commands work today.

Released under [CC BY 4.0](LICENSE).
