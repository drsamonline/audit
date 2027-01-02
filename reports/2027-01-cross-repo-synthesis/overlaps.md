# Overlaps between omnishell and the standalone apps — measured 2027-01-02

`omnishell` is a 20-crate workspace that carries a hub and 18 small tools. Four of those tools
look like standalone repos in the same batch. This is what the code says about each pair.

| Pair | Lines | Tests | What each one actually does |
|---|---|---|---|
| `omnishell-winmgr` vs **traymini** | 548 vs 3,757 | — vs 11 | winmgr: pin, roll up, resize. traymini: hide to tray, always on top, opacity, auto-rules, global hotkeys, title-bar button |
| `omnishell-launcher` vs **nexdir** | 2,114 vs 410 | — vs 2 | launcher: Alt+Space, indexes installed apps. nexdir: indexes project folders, reads `.git/HEAD`, opens terminal / explorer / VS Code |
| `omnishell-search` vs nexdir | 2,637 vs 410 | — vs 2 | search: NTFS MFT/USN file and text index. nexdir has no index — it reads the folder list only |
| `omnishell-taskmgr` vs **iotrap** / **netguard** | 4,385 vs 584 / 824 | — vs 3 / 2 | taskmgr: processes and resource use. iotrap: disk latency and per-PID stalls. netguard: sockets, kill, firewall port lock |

## What I recommend

1. **traymini is the window manager; `omnishell-winmgr` stays a tile.** traymini is seven times the
   code, has the tests, and owns the tray, the rules and the hotkeys. Do not grow the tray/rules
   behaviour inside omnishell — the hub tile keeps pin / roll / resize and nothing else.
2. **launcher and nexdir are not the same job.** One launches installed applications, the other
   opens repositories. Keep both. If anything, nexdir can grow a "launch in omnishell" button later.
3. **No merge for search, taskmgr, iotrap, netguard.** The measured overlap is a word, not code.
4. **Nothing to retire.** All of these build, test and ship on their own CI.

## Evidence

    find omnishell/crates/<crate> -name '*.rs' | xargs wc -l
    find <standalone>/src -name '*.rs' | xargs wc -l ; grep -c '#\[test\]'
