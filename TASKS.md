# TASKS.md — Task Board

## Tổng quan

Task board này theo dõi tất cả tasks đang chạy trong hệ thống.

## Task States

```
Inbox → Assigned → In Progress → Review → Done | Failed
```

## Cách dùng

1. Task mới → thêm vào ## Inbox với timestamp
2. Khi spawn agent → chuyển sang ## Assigned + ghi agent
3. Agent start → chuyển sang ## In Progress
4. Artifact produced → chuyển sang ## Review + mention Searlock
5. Review passed → chuyển sang ## Done
6. Failed/blocked → chuyển sang ## Failed + ghi lý do

---

## Done

- [x] `2026-04-07` Research: Vietnamese economic & real estate law DB + optimal storage/retrieval | DONE

## In Progress

<!-- Tasks đang chạy -->

---

## Review (Awaiting Searlock)

<!-- Artifacts chờ review -->

---

## Done

<!-- Tasks hoàn thành -->

---

## Failed

<!-- Tasks thất bại -->

---

_Last updated: auto by Oculus_
