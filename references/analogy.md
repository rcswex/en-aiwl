# The commands as AI-SQL and PowerShell

This is an analogy that shows the principle, for anyone, person or AI, who already reads SQL or PowerShell. It is not an implementation. AI-SQL is an imagined extension of SQL, and no database runs it. The tables, and functions such as `Invoke-Wrap` and `Edit-It`, are invented. Do not run any of it when a command is given: do the work itself. Where this page and [SKILL.md](../SKILL.md) differ, SKILL.md holds.

AI-SQL keeps the ordinary words of SQL and adds these. Other capitals mean what they say in English.

| AI-SQL | What it means |
| --- | --- |
| `DO … BEFORE, AFTER, THEN` | Carry out a piece of work, in that order |
| `REQUIRED` | A step that may not be skipped |
| `ON DOUBT MAY ASK, DECIDE` | In doubt, ask the user, or settle it and mark it |
| `ONLY` | This far and no further |
| `FROM NOW ON` | Holds until changed |
| `SAY, REPORT` | Write in the conversation, or give the state |
| `ASK … EXPECT` | Put a question and wait for this answer |
| `PROPOSE` | Offer something that is not yet settled |
| `REWRITE … KEEPING` | Change the wording and keep what is named |
| `MEANING` | Go by sense, not by matching letters |
| `UNTIL` | Repeat until this is so |
| `BY ai` | The AI chooses when and how |
| `DRY RUN` | Try it and show the result. Nothing takes effect |
| `TRACK` | A line of work beside the main one |
| `APPROVE, GRANT … ONCE` | Approval of a draft or a merge, or leave to publish, once |
| `DELIVER, PUBLISH` | Hand to the user, or make public |
| `GRANT USE, SELECT ON … TO stack` | Let one stack use a tool, or only look at it |
| `EVERY DAY AT` | Do it at that hour |

## 1. The tables imagined

```sql
-- steps, main and side
CREATE TABLE job (id, what, state, due, seen, ord);
-- the work itself
CREATE TABLE doc (id, part, title, body, fit);
-- the stack
CREATE TABLE stack (id, item, state, ask, advice,
  mark, urgent, ord, changed);
-- the archive
CREATE TABLE log (id, note, settled);
-- the base
CREATE TABLE base (path, kind, stack_id, version);
```

## 2. A whole line

> INSERT. FIRST, MUST VERIFY. THEN, TO DISK. BRIEF.

```sql
SET reply = 'short';
-- VERIFY: said last, done first
DO verify BEFORE insert REQUIRED;
INSERT INTO doc VALUES ('her words') THEN REWRITE joints;
SAVE doc TO FILE 'map.md';
```

```powershell
# MUST: no check, no next step
$ErrorActionPreference = 'Stop'
Test-It $it; Add-It $it; $doc | Out-File map.md
$result | Select-Object Summary
```

## 3. The 80 basic commands

| Command | AI-SQL | PowerShell |
| --- | --- | --- |
| BRIEF | `SET reply = 'short' -- the work stays whole` | `$result \| Select-Object Summary` |
| ANSWER | `SAY CASE WHEN ok THEN 'ALL CLEAR' ELSE why END FROM test` | `if ($ok) { 'ALL CLEAR' } else { $why }` |
| NOTED | `UPDATE job SET seen = TRUE WHERE id = 7 -- not done` | `$order.Read = $true # not .Done` |
| CLEAR? | `ASK ai 'Understood?' EXPECT 'CLEAR.'` | `if ($order.Read) { 'CLEAR.' }` |
| STATUS | `REPORT what, state FROM job` | `Get-Job \| Select-Object Name, State` |
| ETA | `REPORT due FROM job WHERE id = 7` | `(Get-Date).AddMinutes($left)` |
| FULL ETA | `REPORT MAX(due) FROM job -- tests and delivery too` | `(Get-Date).AddMinutes(($steps \| Measure-Object Left -Sum).Sum)` |
| HENCEFORTH | `SET zone = 'Eastern' FROM NOW ON` | `$PSDefaultParameterValues['Get-ETA:Zone'] = 'Eastern'` |
| FIRST | `DO verify BEFORE insert` | `Test-It $it; Add-It $it # said last, done first` |
| THEN | `DO wrap AFTER insert` | `Complete-It $it; if ($?) { Invoke-Wrap $it }` |
| MUST | `DO verify REQUIRED -- no pass, no next step` | `param([Parameter(Mandatory)] $Verified)` |
| QUIETLY | `SET report = NONE` | `$ProgressPreference = 'SilentlyContinue'` |
| CARRY ON | `RESUME job 7 KEEPING rules` | `& $job @lastParams # same parameters` |
| MAY ASK | `DO work ON DOUBT MAY ASK` | `if ($doubt -gt $worthAsking) { Read-Host $question }` |
| DON'T ASK | `DO work ON DOUBT DECIDE` | `Invoke-Work $it -Confirm:$false` |
| HEADS DOWN | `SET report = NONE; DO work ON DOUBT DECIDE` | `$ProgressPreference = 'SilentlyContinue'; Invoke-Work $it -Confirm:$false` |
| ATTEND | `ASK ai 'Present?' EXPECT 'HERE.'` | `if (Test-Connection $ai -Count 1 -Quiet) { 'HERE.' }` |
| HOLD | `PAUSE job 7 BEFORE NEXT STEP` | `Suspend-Job $job` |
| STOP | `STOP job 7 -- the others go on` | `Stop-Job $job # the others go on` |
| RESUME | `RESUME job WHERE what = 'main'` | `Pop-Location` |
| SELF-RESUME | `DO errand THEN RESUME job BY ai` | `Push-Location $errand; try { Invoke-Work } finally { Pop-Location }` |
| SHELVE | `UPDATE plan SET active = FALSE WHERE name = 'map'` | `Disable-ScheduledTask 'map'` |
| UNSHELVE | `UPDATE plan SET active = TRUE WHERE name = 'map'` | `Enable-ScheduledTask 'map'` |
| DROP | `DELETE FROM plan WHERE name = 'map'` | `Unregister-ScheduledTask 'map'` |
| ONLY THIS | `UPDATE doc SET body = 'new' ONLY WHERE id = 12` | `$doc \| Where-Object Id -eq 12 \| Edit-It` |
| SOLELY | `SET allowed = ONLY verify` | `param([ValidateSet('Verify')] $Action)` |
| WOULD QUOTE | `PROPOSE QUOTE 'listen' FOR doc` | `$quote = @{ Text = 'listen'; Approved = $false }` |
| NO FIT | `UPDATE quote SET fits = FALSE KEEPING body` | `$quote.Fits = $false # the quote is kept` |
| STOCK IT | `INSERT INTO material VALUES ('her words') -- use undecided` | `$material += $it # use undecided` |
| NOT WORTH IT | `SELECT name FROM plan WHERE gain <= cost THEN SKIP` | `if ($gain -le $cost) { return }` |
| LOOK UP | `SEARCH web FOR 'New Year' RETURNING fact, source` | `$fact = Invoke-RestMethod $url; $source = $url` |
| VERIFY | `COMPARE doc WITH source RETURNING differences` | `Compare-Object $text $source` |
| TEST ALL | `TEST ALL parts, joints` | `Invoke-Pester -Path . # joints included` |
| N.B. | `NOTE 'the key must serve every map' ON job` | `# the key must serve every map` |
| ALSO RECORD | `DO change ALSO INSERT INTO log VALUES ('old title')` | `Add-Content notes.md $oldTitle` |
| OPEN TRACK | `OPEN TRACK 2 FOR options` | `$side = Start-Job { Get-Options }` |
| CLOSE TRACK | `CLOSE TRACK 2 -- not merged by itself` | `Stop-Job $side # no Receive-Job` |
| PRICK | `UPDATE doc REPLACE 'old' WITH 'new' ONLY WHERE id = 12 THEN RESUME` | `$doc[12] = $doc[12] -replace 'old', 'new'` |
| HOP | `SELECT signature FROM letter ONLY WHERE id = 3` | `Invoke-Command $elsewhere { Get-Item signature }` |
| BACK OUT | `STOP errand THEN RESUME job` | `Exit-PSSession` |
| WEIGH | `DRY RUN UPDATE doc SET title = 'new' RETURNING gain, cost` | `Rename-Item old.md new.md -WhatIf` |
| OPTIONS | `PROPOSE 3 plans ORDER BY gain - cost DESC` | `$plans \| Sort-Object Score -Descending \| Select-Object -First 3` |
| AGREED | `UPDATE ask SET answer = advice WHERE advice IS NOT NULL` | `$asks \| Where-Object Advice \| ForEach-Object { $_.Answer = $_.Advice }` |
| PIN DOWN | `REWRITE plan AS steps (ord, what, test)` | `$plan \| Select-Object Order, Step, Test \| Export-Csv plan.csv` |
| SWAP IN | `UPDATE doc SET title = 'new'` | `$title = $it` |
| ALSO CHANGE | `UPDATE doc SET body = 'new' WHERE part IN ('cover', 'title')` | `'cover', 'title' \| ForEach-Object { $doc.$_ = $new }` |
| RIPPLE | `UPDATE doc REPLACE 'old' WITH 'new' CASCADE` | `$files \| Where-Object { -not $_.KeepOld } \| Edit-It` |
| PERVADE | `REWRITE ALL doc IN TONE 'family'` | `$doc \| ForEach-Object { Set-Tone $_ 'family' }` |
| ALIGN | `REWRITE doc 2, 3 LIKE doc 1` | `$b.Style = $a.Style` |
| SMOOTH | `REWRITE joints FROM doc ORDER BY id` | `foreach ($i in 1..($doc.Count - 1)) { Repair-Join $doc[$i-1] $doc[$i] }` |
| DEDUPE | `MERGE DUPLICATES IN idx BY MEANING` | `$index \| Sort-Object Name -Unique` |
| TO DISK | `SAVE doc TO FILE 'map.md'` | `$it \| Out-File map.md` |
| IN CHAT | `SAY doc -- no file` | `$it \| Out-Host # no file` |
| ALSO IN CHAT | `UPDATE doc SET body = 'new' ALSO SAY body` | `$it \| Tee-Object map.md` |
| BACKFILL | `UPDATE doc SET body = 'found' WHERE body IS NULL` | `$doc \| Where-Object { -not $_.Body } \| ForEach-Object { $_.Body = $found }` |
| REPUBLISH | `PUBLISH doc TO outer_doc -- after GRANTED` | `git push origin main # after GRANTED` |
| TO MEMORY | `SAVE 'keep her words' TO MEMORY` | `Add-Content memory.md 'keep her words'` |
| INSTALL | `SELECT name FROM skill WHERE installed` | `Get-Module -ListAvailable` |
| DIG | `SEARCH ALL doc FOR MEANING 'visa'` | `Get-ChildItem -Recurse \| Select-String 'visa' -Context 2` |
| BEST SPOT | `SELECT id FROM doc ORDER BY fit DESC LIMIT 1 BY ai` | `$spot = $doc \| Sort-Object Fit \| Select-Object -Last 1` |
| INSERT | `INSERT INTO doc VALUES ('her words') THEN REWRITE joints` | `$doc.Insert($spot, $it); Repair-Join $doc` |
| ADD LINE | `UPDATE doc APPEND ' One line.' WHERE id = 12` | `$caption += ' One line.'` |
| GENERALIZE | `REWRITE map_key FOR ALL map` | `function Get-Key($Map) { $Map.Key } # any map` |
| POLISH | `REWRITE doc 12 KEEPING MEANING` | `$doc[12] = Edit-Wording $doc[12] -KeepMeaning` |
| OR SAY | `PROPOSE OTHER WORDS FOR doc 12` | `Get-Rewording $it` |
| COMPLETE | `DO work ON doc UNTIL missing = 0` | `while ($todo = $doc \| Where-Object { -not $_.Done }) { $todo \| Complete-It }` |
| WRAP UP | `MERGE draft INTO final WHERE kept -- adds nothing` | `$draft \| Where-Object Keep \| Sort-Object Order` |
| SELF-WRAP | `DO wrap ON doc WHEN ready BY ai` | `if ($ai.ThinksReady) { Invoke-Wrap $it }` |
| SELF-ADAPT | `SET method = 'best' WHEN conditions CHANGE BY ai` | `$method = if ($conditionsChanged) { 'b' } else { 'a' }` |
| SELF-IMPROVE | `REWRITE doc UNTIL better IS NULL BY ai` | `while ($better = Find-Better $it) { $it = $better }` |
| WRAP ALL | `DO wrap ON ALL book` | `Invoke-Wrap $book` |
| WRAP GLOBAL | `DO wrap ON ALL book, map THEN TEST joints` | `Invoke-Wrap ($book + $map)` |
| SELF-WRAP ALL | `DO wrap ON ALL book WHEN ready BY ai` | `if ($ai.ThinksReady) { Invoke-Wrap $book }` |
| SELF-WRAP GLOBAL | `DO wrap ON ALL book, map WHEN ready BY ai` | `if ($ai.ThinksReady) { Invoke-Wrap ($book + $map) }` |
| SPRINT | `DO ALL job WHERE state <> 'done' THEN DELIVER` | `Get-Job \| Wait-Job \| Receive-Job` |
| MAKE IT SHINE | `REWRITE doc UNTIL flaw = 0 -- layout too` | `while (Find-Flaw $it) { Repair-Flaw $it }` |
| MAKE IT RIGHT | `REWRITE doc UNTIL fact_flaw + logic_flaw + use_flaw = 0` | `while (Find-Flaw $it -Kind Fact, Logic, Use) { Repair-Flaw $it }` |
| FINAL | `DO save AFTER ALL job` | `try { Invoke-Work } finally { $it \| Out-File map.md }` |
| OVER | `PASS TURN TO ai` | `return # your turn` |
| AWAITING | `PASS TURN TO ai EXPECT 'NOTED.' THEN DELIVER` | `'NOTED.'; $job \| Wait-Job \| Receive-Job` |

## 4. The 60 module commands

| Command | AI-SQL | PowerShell |
| --- | --- | --- |
| ENTER | `SET language = 'aiwl' FROM NOW ON` | `Import-Module aiwl` |
| LEAVE | `SET language = 'plain' KEEPING stack` | `Remove-Module aiwl # stack.md stays` |
| BASICS ONLY | `SET commands = ONLY basic KEEPING stack` | `Import-Module aiwl -Function $basic80` |
| DRAFT IT | `APPROVE stack 3 FOR DRAFT` | `New-Item draft/3.md` |
| PASSED | `APPROVE stack 3 FOR MERGE` | `git merge draft-3` |
| GRANTED | `GRANT PUBLISH ON doc TO ai ONCE` | `if ((Read-Host "$list GRANT?") -eq 'GRANTED') { git push origin main }` |
| BASE | `REPORT kind, path FROM base -- hard, soft or none` | `Get-ChildItem base -Recurse` |
| HARD BASE | `SAVE stack, sample, source TO base BY stack_id` | `Copy-Item stack.md, samples, src base -Recurse` |
| SOFT BASE | `SAVE stack TO FILE 'stack.md' -- text only` | `$stack \| Set-Content stack.md # no samples` |
| NO BASE | `SAY stack WITH 'not saved, gone with the session'` | `$stack \| Out-Host; Write-Warning 'not saved, gone with the session'` |
| INNER BASE | `SELECT * FROM base -- transcripts and past versions too` | `Get-ChildItem base -Recurse -Force` |
| OUTER BASE | `SELECT * FROM base WHERE kind IN ('product', 'source')` | `Copy-Item product, src outer -Recurse # GRANT? first` |
| DELIVERABLE | `SELECT * FROM base WHERE kind = 'product'` | `Get-ChildItem outer/product` |
| DELIVERY | `SELECT * FROM base WHERE kind = 'product' -- same as DELIVERABLE` | `Get-ChildItem outer/product # same as DELIVERABLE` |
| ARCHIVE | `SAVE stack TO ARCHIVE ONLY WHERE changed` | `git add -u; git commit -m 'changes only'` |
| FLUSH | `SAVE stack TO ARCHIVE ONLY WHERE changed NOW` | `$writer.Flush()` |
| READ BACK | `ASK user EACH item FROM log WHERE NOT settled` | `foreach ($x in $backlog) { Read-Host $x }` |
| PACK UP | `SAVE stack TO ARCHIVE THEN STOP archive` | `$writer.Flush(); $writer.Close()` |
| BACKLOG | `SELECT * FROM log WHERE NOT settled` | `($log \| Where-Object { -not $_.Settled }).Count` |
| SETTLE | `UPDATE log SET settled = TRUE WHERE id = 5` | `$log[5].Settled = $true` |
| UNDO | `ROLLBACK 1 STEP` | `git revert HEAD # one step only` |
| NEW TO STACK | `INSERT INTO stack VALUES ('print view') AS DRAFT` | `$stack.Add(@{ Item = 'print view'; State = 'draft' })` |
| STACK IT | `INSERT INTO stack AS CASE WHEN passed THEN READY ELSE DRAFT END` | `$x.State = if ($x.Approved -eq 'passed') { 'ready' } else { 'draft' }` |
| SLOT IN | `INSERT INTO stack VALUES ('print view') AS DRAFT AFTER stack 2` | `$stack.Insert(2, @{ Item = 'print view'; State = 'draft' })` |
| SAMPLE FIRST | `DO sample ON stack 2 THEN ASK user` | `Copy-Item page.html samples/2.html` |
| SAMPLE | `DO sample ON stack 3 -- a look, changes nothing` | `New-Sample 3 \| Out-Host` |
| PENDING | `PAUSE stack 2 UNTIL user ANSWERS RETURNING ask, advice` | `$stack \| Where-Object State -eq pending \| Select-Object Id, Ask, Advice` |
| MARK STACK | `MARK stack BY CONFIDENCE ONLY WHERE changed` | `Write-Host $new -ForegroundColor Blue # or Red, Gray` |
| PLUNGE | `DO advice ON stack 4 ON DOUBT DECIDE` | `$pending \| Where-Object Advice \| ForEach-Object { $_.State = 'ready' }` |
| TRY PLUNGE | `DRY RUN DO advice ON stack 4` | `Merge-Item 4 -WhatIf` |
| REHEARSE | `DRY RUN DO ALL stack RETURNING flaws` | `$stack \| Merge-Item -WhatIf` |
| FULL PLUNGE | `SELECT COUNT(*) = 0 FROM stack WHERE state = 'pending' -- a state, no order` | `$allThrough = -not $pending` |
| EXECUTE | `COMMIT stack ELSE SAY 'REGRET, CANNOT.' WITH why` | `try { $stack \| Merge-Item } catch { "REGRET, CANNOT. $_" }` |
| INK IN | `UPDATE stack SET mark = NULL -- all colours` | `$stack \| ForEach-Object { $_.Mark = $null }` |
| SEAL STACK | `ASK user 'SEAL?' WITH grey, red THEN LOCK stack` | `if ((Read-Host "$grey grey, $red red. SEAL?") -eq 'SEAL') { Lock-Stack }` |
| PULL | `UPDATE stack SET state = 'draft' WHERE id = 5` | `$stack[5].State = 'draft' # nothing deleted` |
| LIST STACK | `REPORT id, state, item FROM stack` | `$stack \| Format-Table Id, State, Item` |
| SORT STACK | `REPORT ALL stack ORDER BY urgent DESC, id DESC KEEPING id` | `$stack \| Sort-Object Urgent, Id -Descending` |
| STACK TOP | `SELECT * FROM stack ORDER BY ord LIMIT 1` | `$stack[0]` |
| STACK BOTTOM | `SELECT * FROM stack ORDER BY ord DESC LIMIT 1` | `$stack[-1]` |
| CHECK STACK | `REPORT sealed, unsealed, pending, missed FROM stack` | `$stack \| Group-Object State -NoElement` |
| FISH | `SELECT * FROM chat EXCEPT stack BY MEANING` | `$said \| Where-Object { $_ -notin $stack.Item }` |
| SPOT CHECK | `SELECT flaw, fix FROM doc LIMIT 5 THEN ASK user -- mend after PASSED` | `$doc \| Get-Random -Count 5 \| Find-Flaw # mend after PASSED` |
| BIG STACK | `WHEN COUNT(stack) = 100 OPEN NEW stack` | `if ($stack.Count -ge 100) { New-Stack }` |
| GIANT STACK | `WHEN COUNT(stack) = 1000 OPEN NEW giant_stack` | `$giant = 1..10 \| ForEach-Object { New-Stack }` |
| OVERFLOW | `WHEN stack > capacity SAY 'OVERFLOW'` | `if ($size -gt $limit) { throw 'OVERFLOW' }` |
| PREVIEW | `SELECT * FROM stack -- only a look` | `Copy-Item draft/book.pdf preview/` |
| MAIN TRACK | `SELECT * FROM TRACK 1` | `git switch main` |
| SIDE TRACK | `SELECT * FROM TRACK 2` | `git switch side` |
| MERGE TRACK | `MERGE TRACK 2 INTO TRACK 1 ON CONFLICT ASK user` | `$side.Count; git merge side # on conflict, the user chooses` |
| WORD BACK | `SAY message THEN PAUSE UNTIL reply = 'back'` | `$message \| Set-Clipboard; $reply = Read-Host 'their words'` |
| TOOLS | `SELECT name, state FROM tools` | `Get-Tool \| Select-Object Name, State` |
| PLUG IN | `GRANT USE ON calendar TO stack 1` | `$stack[1].Tools += 'calendar'` |
| READ ONLY | `GRANT SELECT ON calendar TO stack 1` | `$cal = [IO.File]::OpenRead('calendar.ics')` |
| MAY WRITE | `GRANT INSERT, UPDATE ON calendar TO stack 1 -- not DELETE` | `$cal = [IO.File]::OpenWrite('calendar.ics')` |
| UNPLUG | `REVOKE ALL ON calendar FROM stack 1` | `$cal.Dispose()` |
| DISPATCH | `DO search BY helper RETURNING result ONLY` | `$job = Start-Job { Find-Record 'old files' }` |
| WAIT FOR | `PAUSE stack 1 UNTIL pictures = 'here' THEN DO test` | `while (-not (Test-Path pictures)) { Start-Sleep 60 }; Test-It $it` |
| SCHEDULE | `DO report EVERY DAY AT '08:00'` | `Register-ScheduledJob -Name report -Trigger (New-JobTrigger -Daily -At 8am) -ScriptBlock { Get-Progress }` |
| CAP | `SET limit = '1 hour' THEN REPORT BEFORE limit` | `$null = Wait-Job $job -Timeout 3600` |
