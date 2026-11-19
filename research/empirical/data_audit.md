# Data audit: public picker-vs-lock outcome data (checked 2026-11-11, EST)

| Source | What a record has | Records | Failure data? | Terms |
|---|---|---|---|---|
| LPU GitHub `apps/api/src/data/allUnclaimedEvidence.json` (also assets.lpubelts.com/data/deprecated/unclaimedEvidence.json, 3,535-row subset) | picker tab name, LPU lock id + name, entry date (= row creation time, not necessarily pick date), video URL, lock's belt. **No picker belt at time, no time-to-open.** | 6,869 rows; 88 pickers (81 with >=5 locks); 404 lock entries; 2018-2024 | None (successes only) | Repo is Unlicense (public domain) for code; data rows are user handles + links, no separate data licence stated |
| assets.lpubelts.com/data/scorecardStats.json `lockCountsByUserBelt` | per lock: number of scorecard picks split by the picker's **current** belt (aggregate only) | 823 locks, 887 scorecard users | None | no licence stated |
| assets.lpubelts.com/data/leaderboardData.json | per user: counts (own, picked, recorded, dan points, black-belt date) - no lock ids | 5,626 users | None | no licence stated |
| GitHub `collectionStatsDaily.json` `blackBelts` | user, black-belt acquired date | 109 | n/a | - |
| assets.lpubelts.com/data/recentAwardsEvidence.json | last ~100 belt awards with video link + lock | 100 evidence, 21 awards | None | - |
| GitHub `classification-votes-historical.json` | belt **votes** on locks with comments (expert opinion, not outcomes) | 3,065 votes | n/a | - |
| GitHub `redditBelts/RedditSyncRequests.json` | r/lockpicking belt-request modmail: free text, requested belt, lock name, video | 1,494 | No (requests only; approvals/denials not recorded). Contains private modmail + Discord usernames: not used | - |
| reddit.com JSON (r/lockpicking belt requests) | - | not reachable from this machine (HTTP 403) | - | Reddit API terms |
| Per-user scorecards (picked lists with dates) | exist in LPU Firestore | not public | - | - |

Survivorship: every public source records only successful picks. Nothing records attempts that failed, abandoned locks, time spent, or the
picker's belt at the time. Recorded dates are when a row was entered; 58 picker-days hold 5+ rows (bulk backfill), and Black-belt locks
appear among the first 10 entries of 71 of 81 pickers, so entry order mostly reflects when people started logging, not how skill grew.
None of the four lever locks of interest is well covered: Yale 5-lever sashlock 0 records; Chubb "Definitive" mortise 1 picker;
NATO Mersey 2-3 pickers each; Fichet 450 (0 mastered) 10 pickers.
