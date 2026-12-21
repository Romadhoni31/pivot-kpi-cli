import argparse, csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kpi

def main():
    p = argparse.ArgumentParser(description='Pareto 80/20 KPI table from CSV')
    p.add_argument('csv_path', type=Path)
    p.add_argument('--dim', required=True)
    p.add_argument('--metric', required=True)
    p.add_argument('--format', choices=['json', 'md'], default='json')
    args = p.parse_args()
    with args.csv_path.open('r', encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    tbl = kpi.pareto_table(rows, args.dim, args.metric)
    if args.format == 'json':
        print(json.dumps(tbl, indent=2))
    else:
        print(f'| {args.dim} | {args.metric} | share_pct | cum_pct |')
        print('| --- | ---: | ---: | ---: |')
        for r in tbl:
            print(f"| {r[args.dim]} | {r[args.metric]:.2f} | {r['share_pct']:.1f}% | {r['cum_pct']:.1f}% |")

if __name__ == '__main__':
    main()
