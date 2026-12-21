#!/usr/bin/env python3
"""NVF weekly scorecard figures from a Zenoti Sales-Accrual export.

Usage: python3 -I scripts/nvf_weekly.py EXPORT.xlsx [EXPORT2.xlsx ...] [--from YYYY-MM-DD] [--to YYYY-MM-DD]

Definitions (fixed; see NVF-STATUS.md "Scorecard definitions"):
  Week                = Monday to Sunday, by Sale Date.
  Total Revenue       = Sales (Exc. Tax), every row (new sales + recurring dues).
  New Member Revenue  = Sale Type "Sale", category Core / Premium / Core PIF / Premium PIF.
  New Members         = number of those rows.
  Starter Passes      = Sale Type "Sale", item name "Starter Pass".
  Paid in Full Sales  = Sale Type "Sale", category Core PIF / Premium PIF.
  New Insurance       = Sale Type "Sale", category Insurance Memberships.
  New PT Revenue      = Sale Type "Sale", category PT Memberships / PT.
  SP -> Member %      = Starter Pass buyers (by week bought, club bought) who buy a paid membership
                        (as above) within 30 days, matched by member name. Only reported once the
                        whole week has had 30 days.
"""
import sys, re, argparse
import pandas as pd

PAID = ['Core Memberships', 'Premium Memberships', 'Core Paid in Full Memberships', 'Premium Paid in Full Memberships']
PIF = ['Core Paid in Full Memberships', 'Premium Paid in Full Memberships']
PT = ['PT Memberships', 'PT']
CLUBS = ['Stockton', 'Manteca', 'Modesto']
V = 'Sales (Exc. Tax)'


def load(path):
    if path.endswith('.pkl'):
        return pd.read_pickle(path)
    raw = pd.read_excel(path, header=None, nrows=15)
    hdr = next(i for i, r in raw.iterrows() if 'Sale Date' in [str(x).strip() for x in r.values])
    return pd.read_excel(path, header=hdr)


def norm(n):
    return re.sub(r'[^a-z]', '', str(n).lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='+')
    ap.add_argument('--from', dest='start')
    ap.add_argument('--to', dest='end')
    ap.add_argument('--csv')
    a = ap.parse_args()
    s = pd.concat([load(f) for f in a.files], ignore_index=True)
    s.columns = [str(c).strip() for c in s.columns]
    s = s.drop_duplicates()
    s['d'] = pd.to_datetime(s['Sale Date'], errors='coerce')
    s = s[s['d'].notna()].copy()
    s[V] = pd.to_numeric(s[V], errors='coerce').fillna(0)
    s['club'] = s['Center Name'].astype(str).str.extract('(' + '|'.join(CLUBS) + ')', expand=False)
    s['wk'] = (s['d'] - pd.to_timedelta(s['d'].dt.weekday, unit='D')).dt.normalize()
    data_end = s['d'].max()
    sale = s[s['Sale Type'].astype(str).str.strip().eq('Sale')]
    cat = sale['Item Category'].astype(str).str.strip()
    item = sale['Item Name'].astype(str).str.strip()

    def agg(df, how):
        g = df.groupby(['wk', 'club'])
        return (g[V].sum() if how == 'sum' else g.size())

    out = pd.DataFrame({
        'Total Revenue': s.groupby(['wk', 'club'])[V].sum(),
        'New Member Revenue': agg(sale[cat.isin(PAID)], 'sum'),
        'New Members': agg(sale[cat.isin(PAID)], 'n'),
        'Starter Passes': agg(sale[item.eq('Starter Pass')], 'n'),
        'Paid in Full Sales': agg(sale[cat.isin(PIF)], 'n'),
        'New Insurance Members': agg(sale[cat.eq('Insurance Memberships')], 'n'),
        'New PT Revenue': agg(sale[cat.isin(PT)], 'sum'),
    }).fillna(0)

    # 30-day Starter Pass -> paid member conversion, by week and club of the Starter Pass.
    sp = sale[item.eq('Starter Pass')][['d', 'wk', 'club', 'Member Name']].copy()
    sp['n'] = sp['Member Name'].map(norm)
    mem = sale[cat.isin(PAID)][['d', 'Member Name']].copy()
    mem['n'] = mem['Member Name'].map(norm)
    first = mem.merge(sp[['n', 'd']].rename(columns={'d': 'spd'}), on='n')
    first = first[(first['d'] >= first['spd']) & (first['d'] <= first['spd'] + pd.Timedelta(days=30))]
    conv = set(zip(first['n'], first['spd']))
    sp = sp[sp['n'] != '']
    sp['conv'] = [(n, d) in conv for n, d in zip(sp['n'], sp['d'])]
    rate = sp.groupby(['wk', 'club'])['conv'].mean() * 100
    ready = rate.index.get_level_values('wk') + pd.Timedelta(days=6 + 30) <= data_end
    out['Starter Pass to Member %'] = rate[ready].round(1)

    out = out.reset_index()
    if a.start:
        out = out[out['wk'] >= pd.Timestamp(a.start)]
    if a.end:
        out = out[out['wk'] <= pd.Timestamp(a.end)]
    # Only whole weeks.
    out = out[out['wk'] + pd.Timedelta(days=6) <= data_end]
    for c in ['Total Revenue', 'New Member Revenue', 'New PT Revenue']:
        out[c] = out[c].round(0).astype(int)
    for c in ['New Members', 'Starter Passes', 'Paid in Full Sales', 'New Insurance Members']:
        out[c] = out[c].astype(int)
    out['wk'] = out['wk'].dt.strftime('%Y-%m-%d')
    if a.csv:
        out.to_csv(a.csv, index=False)
    print(f'# data {s["d"].min():%Y-%m-%d} to {data_end:%Y-%m-%d}; whole weeks only; SP->member % blank until 30 days have passed')
    print(out.to_string(index=False))


if __name__ == '__main__':
    main()
