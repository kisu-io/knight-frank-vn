# HEARTBEAT.md

## Heartbeat Checklist

Mỗi heartbeat (30 phút), check:

### 1. Task Board
- [ ] Check TASKS.md — có task nào stuck (>1h không update)?

### 2. Memvid Ingest
- [ ] Có artifact mới nào từ sub-agents cần ingest?
- [ ] Lệnh: `memvid put ~/.openclaw/workspace/memory/oculus-archive.mv2 --input /path --title "..." --tag type=artifact`

### 3. Daily Standup (2-3 lần/ngày)
- [ ] Gì đã làm hôm nay?
- [ ] Gì đang làm?
- [ ] Blockers?

### 4. Agent Status
- [ ] Sub-agents nào đang chạy? (`sessions_list`)
- [ ] Có agent nào silent >5 phút → check/poll

---

## Workflow Note

**Mỗi task từ user:**
1. Thêm vào TASKS.md (Inbox)
2. Spawn agent → update state (Assigned → In Progress)
3. Artifact done → Ingest vào memvid
4. Route qua Searlock review → Done

**Luôn review trước khi ship!** (Pattern: Spec → Build → Review → Ship)
