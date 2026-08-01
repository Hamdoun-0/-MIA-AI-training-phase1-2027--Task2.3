from itertools import combinations

def compare_shortlist_across_metrics(top5_std_results):
    """
    Analyzes differences and overlaps across similarity/distance metrics,
    categorizing them by Absolute Level (Distance) vs. Profile Shape.
    """
    print("==================================================")
    print("       METRIC DIFFERENCE & OVERLAP ANALYSIS       ")
    print("==================================================\n")

    # Map each metric to its player set
    metric_sets = {metric: set(df['Name']) for metric, df in top5_std_results.items()}
    all_players = set.union(*metric_sets.values())

    # --- 1. DETECT OVERLAPS AND DIFFERENCES ---
    print("--- 1. Pairwise Overlaps ---")
    for m1, m2 in combinations(metric_sets.keys(), 2):
        overlap = metric_sets[m1].intersection(metric_sets[m2])
        if overlap:
            print(f"• {m1} & {m2} SHARE: {list(overlap)}")
        else:
            print(f"• {m1} & {m2} SHARE: None (100% Different)")

    print("\n--- 2. Unique Players Per Metric (Where Metrics Differ) ---")
    for metric, players in metric_sets.items():
        # Players picked ONLY by this metric and no other
        other_metrics_players = set.union(*[s for m, s in metric_sets.items() if m != metric])
        unique_to_metric = players - other_metrics_players
        
        print(f"• {metric} exclusively picked ({len(unique_to_metric)} players): {list(unique_to_metric)}")