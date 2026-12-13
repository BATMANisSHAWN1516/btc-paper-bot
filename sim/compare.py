"""Same made-up days, run with different rule settings, side by side."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import scenarios as S

VARIANTS = {
    "before fixes (v2.5)": {"stop_on_realized": False, "challenge": {"confirm_quotes": False, "sell_at_half": True}},
    "with fixes (v2.6)": {"stop_on_realized": True, "challenge": {"confirm_quotes": True, "sell_at_half": True}},
    "v2.6, challenge holds to the end": {"stop_on_realized": True, "challenge": {"confirm_quotes": True, "sell_at_half": False}},
}
names = sys.argv[1].split("|") if len(sys.argv) > 1 else list(S.SCENARIOS)
seeds = int(sys.argv[2]) if len(sys.argv) > 2 else 10
print("scenario,variant,days,trades,win_rate,avg_day_3pct,avg_day_6pct,worst_day_6pct,stops,challenge_hit,challenge_bust,challenge_sells")
for name in names:
    for vname, cfg in VARIANTS.items():
        res = [S.run_scenario(name, hours=24, seed=s, cfg=cfg, **S.SCENARIOS[name]) for s in range(seeds)]
        main = [t for r in res for t in r["trades"] if t["book"] == "kalshi"]
        wins = sum(t["result"] == "WIN" for t in main)
        p3 = [r["state"]["bankroll"]["kalshi"] - 400 for r in res]
        p6 = [r["state"]["bankroll"]["kalshi-6pct"] - 400 for r in res]
        hit = sum(r["state"]["challenge"]["kalshi"]["status"] == "HIT" for r in res)
        bust = sum(r["state"]["challenge"]["kalshi"]["status"] == "BUST" for r in res)
        sells = sum("sold-at-half" in t["status"] for r in res for t in r["trades"])
        stops = sum(r["log"].count("STOP ") for r in res)
        probs = sum(len(r["problems"]) for r in res)
        print(f"{name},{vname},{seeds},{len(main)},{wins/max(1,len(main)):.3f},{sum(p3)/seeds:.2f},{sum(p6)/seeds:.2f},{min(p6):.2f},{stops},{hit},{bust},{sells}" + (f",PROBLEMS={probs}" if probs else ""), flush=True)
