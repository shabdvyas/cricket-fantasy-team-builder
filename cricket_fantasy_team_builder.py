"""Cricket Fantasy Team Builder - budget, role quotas and points estimation."""
from collections import Counter

# Sample players: name, role, credits, recent form (avg fantasy points), team
PLAYERS = [
    ("A. Opener", "WK", 9.5, 62, "IND"), ("B. Keeper", "WK", 8.0, 48, "AUS"),
    ("C. Finisher", "WK", 7.5, 41, "ENG"), ("D. Anchor", "BAT", 10.0, 78, "IND"),
    ("E. Stroke-maker", "BAT", 9.0, 66, "AUS"), ("F. Youngster", "BAT", 7.0, 39, "IND"),
    ("G. Veteran", "BAT", 8.5, 55, "ENG"), ("H. Power-hitter", "BAT", 8.0, 58, "WI"),
    ("I. All-rounder", "AR", 9.5, 74, "IND"), ("J. Spinner-AR", "AR", 8.5, 60, "AUS"),
    ("K. Seamer-AR", "AR", 7.5, 44, "NZ"), ("L. Pace Spearhead", "BOWL", 9.0, 68, "IND"),
    ("M. Death Bowler", "BOWL", 8.5, 61, "AUS"), ("N. Leg-spinner", "BOWL", 8.0, 57, "IND"),
    ("O. Swing Bowler", "BOWL", 7.0, 38, "ENG"), ("P. Mystery Spinner", "BOWL", 7.5, 49, "SL"),
    ("Q. Backup Bat", "BAT", 6.5, 30, "NZ"), ("R. Backup Bowler", "BOWL", 6.5, 28, "WI"),
]
ROLE_LIMITS = {"WK": (1, 4), "BAT": (3, 6), "AR": (1, 4), "BOWL": (3, 6)}
BUDGET = 100.0
MAX_PER_TEAM = 7
TEAM_SIZE = 11


def value(player):
    return player[3] / player[2]  # expected points per credit


def build_team(players=PLAYERS):
    """Greedy by value, respecting role minimums first, then budget and team cap."""
    ranked = sorted(players, key=value, reverse=True)
    team, spent = [], 0.0

    def can_add(p, ignore_min=False):
        roles = Counter(x[1] for x in team)
        teams = Counter(x[4] for x in team)
        if len(team) >= TEAM_SIZE or spent + p[2] > BUDGET:
            return False
        if roles[p[1]] >= ROLE_LIMITS[p[1]][1] or teams[p[4]] >= MAX_PER_TEAM:
            return False
        if not ignore_min:  # keep enough slots/credits for unfilled role minimums
            slots_left = TEAM_SIZE - len(team) - 1
            roles[p[1]] += 1
            needed = sum(max(0, lo - roles[r]) for r, (lo, _) in ROLE_LIMITS.items())
            if needed > slots_left:
                return False
        return True

    for p in ranked:  # pass 1: secure role minimums with best value
        roles = Counter(x[1] for x in team)
        if roles[p[1]] < ROLE_LIMITS[p[1]][0] and can_add(p):
            team.append(p); spent += p[2]
    for p in ranked:  # pass 2: fill remaining slots by value
        if p not in team and can_add(p):
            team.append(p); spent += p[2]
    return team, spent


def expected_points(team):
    captain = max(team, key=lambda p: p[3])
    vice = sorted(team, key=lambda p: p[3], reverse=True)[1]
    total = sum(p[3] for p in team) + captain[3] + vice[3] * 0.5  # C=2x, VC=1.5x
    return captain, vice, round(total)


def validate(team, spent):
    roles = Counter(p[1] for p in team)
    checks = [len(team) == TEAM_SIZE, spent <= BUDGET,
              all(lo <= roles[r] <= hi for r, (lo, hi) in ROLE_LIMITS.items()),
              max(Counter(p[4] for p in team).values()) <= MAX_PER_TEAM]
    return all(checks)


def main():
    team, spent = build_team()
    captain, vice, points = expected_points(team)
    print("Cricket Fantasy Team Builder (sample players)")
    print(f"{'Player':<20}{'Role':<6}{'Credits':<9}{'Form':<6}{'Team'}")
    for p in sorted(team, key=lambda x: (list(ROLE_LIMITS).index(x[1]), -x[3])):
        tag = " (C)" if p == captain else " (VC)" if p == vice else ""
        print(f"{p[0] + tag:<20}{p[1]:<6}{p[2]:<9}{p[3]:<6}{p[4]}")
    roles = Counter(p[1] for p in team)
    print("\nFormation:", ", ".join(f"{r} x{roles[r]}" for r in ROLE_LIMITS))
    print(f"Credits used: {spent:.1f}/{BUDGET:.0f}")
    print(f"Captain: {captain[0]} (2x points), Vice-captain: {vice[0]} (1.5x)")
    print(f"Estimated team points: {points}")
    print("Team valid under all rules:", validate(team, spent))


if __name__ == "__main__":
    main()
