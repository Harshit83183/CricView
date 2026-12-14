import pandas as pd
import json
from pathlib import Path
ROOT=Path(__file__).parent

def ratio(a,b): return a/b if b else None

def ranks(values): return [1+sum(y>x for y in values) for x in values]

def batting(g):
    r=int(g.runs.sum()); b=int(g.faced.sum()); o=int(g.outs.sum())
    return dict(runs=r,balls=b,outs=o,avg=ratio(r,o),sr=None if g.missing.any() else ratio(100*r,b))

def build():
    m=pd.read_csv(ROOT/'data/matches_updated_ipl_upto_2025.csv'); d=pd.read_csv(ROOT/'data/deliveries_updated_ipl_upto_2025.csv')
    assert m.matchId.is_unique
    q={'raw deliveries':len(d),'identical rows retained for review':int(d.duplicated().sum()),'unmatched deliveries':int((~d.matchId.isin(m.matchId)).sum()),'missing ball':int(d.ball.isna().sum())}
    raw_count = len(d)
    duplicate_count = int(d.duplicated().sum())
    unmatched_count = int((~d.matchId.isin(m.matchId)).sum())

    required = ['matchId', 'inning', 'batsman', 'bowler',
                'batting_team', 'bowling_team',
                'batsman_runs', 'extras']

    missing_required = int(d[required].isna().sum().sum())

    if unmatched_count:
        raise ValueError('Unmatched match IDs detected')

    if missing_required:
        raise ValueError('Missing required fields detected')

    if (d[['batsman_runs', 'extras']] < 0).any().any():
        raise ValueError('Negative run values detected')

    duplicate_rows = d[d.duplicated()].copy()
    duplicate_rows.to_csv(
        ROOT/'docs/removed_duplicates.csv', index=False
    )

    d = d.drop_duplicates().copy()
    excluded_innings = int((d.inning > 2).sum())

    q['duplicates removed'] = duplicate_count
    q['missing required fields'] = missing_required
    q['excluded additional innings'] = excluded_innings
    q.pop('identical rows retained for review', None)

    m['year']=pd.to_datetime(m.date).dt.year
    d=d.merge(m[['matchId','year']],on='matchId',validate='many_to_one'); d=d[d.inning<=2].copy()
    d['runs']=d.batsman_runs; d['total']=d.runs+d.extras; d['missing']=d.ball.isna()|d.over.isna(); d['faced']=(d.isWide.isna() & ~d.missing).astype(int); d['legal']=(d.isWide.isna() & d.isNoBall.isna() & ~d.missing).astype(int)
    d['outs']=(d.player_dismissed.notna() & ~d.dismissal_kind.isin(['retired hurt'])).astype(int); d['wicket']=d.dismissal_kind.isin(['caught','bowled','lbw','caught and bowled','stumped','hit wicket']).astype(int); d['conceded']=d.total-d[['Byes','LegByes','Penalty']].fillna(0).sum(axis=1)
    # Attribute dismissals to the dismissed player, not necessarily the striker.
    d['striker_out']=d.outs*(d.player_dismissed==d.batsman); d['phase']=pd.cut(d.over,[-1,5,14,99],labels=['Powerplay','Middle','Death'])
    d[['matchId','year','inning','over','ball','batsman','bowler','batting_team','bowling_team','player_dismissed','runs','total','faced','legal','outs','wicket','conceded','missing']].to_csv(ROOT/'data/cleaned.csv',index=False)
    result={}
    for year,g in d.groupby('year'):
        mm=m[m.year==year].sort_values(['date','matchId']); outs=g.groupby('player_dismissed').outs.sum(); players=[]
        for name,h in g.groupby('batsman'):
            r=int(h.runs.sum()); b=int(h.faced.sum()); o=int(outs.get(name,0)); innings=h.groupby(['matchId','inning']).runs.sum(); players.append(dict(name=name,runs=r,balls=b,outs=o,avg=ratio(r,o),sr=None if h.missing.any() else ratio(100*r,b),hundreds=int((innings>=100).sum()),fifties=int(((innings>=50)&(innings<100)).sum())))
        for p,rank in zip(players,ranks([p['runs'] for p in players])): p['rank']=rank
        bowl=[]
        for name,h in g.groupby('bowler'):
            w=int(h.wicket.sum()); c=int(h.conceded.sum()); l=int(h.legal.sum()); bowl.append(dict(name=name,wickets=w,conceded=c,balls=l,economy=None if h.missing.any() else ratio(6*c,l),avg=ratio(c,w)))
        for p,rank in zip(bowl,ranks([p['wickets'] for p in bowl])): p['rank']=rank
        matches=[]
        for row in mm.itertuples():
            h=g[g.matchId==row.matchId]; scores=[dict(team=str(t),runs=int(z.total.sum()),outs=int(z.outs.sum()),balls=int(z.legal.sum())) for t,z in h.groupby('batting_team',sort=False)]; matches.append(dict(id=int(row.matchId),date=row.date,team1=row.team1,team2=row.team2,winner=None if pd.isna(row.winner) else row.winner,scores=scores))
        trend=[]
        for month,h in g.groupby(g.date.str[:7]): trend.append(dict(month=month,runs=ratio(int(h.total.sum()),h.matchId.nunique()),wickets=ratio(int(h.wicket.sum()),h.matchId.nunique())))
        result[str(year)]=dict(runs=int(g.runs.sum()),wickets=int(g.wicket.sum()),matches=len(mm),players=len(set(g.batsman)|set(g.bowler)),bat=sorted(players,key=lambda p:p['rank']),bowl=sorted(bowl,key=lambda p:p['rank']),games=matches,trend=trend,teams=[dict(team=t,runs=int(h.total.sum())) for t,h in g.groupby('batting_team')],phases=[dict(phase=str(t),runs=int(h.total.sum()),rpo=ratio(6*int(h.total.sum()),int(h.legal.sum()))) for t,h in g.groupby('phase',observed=True)])
    (ROOT/'web/data.js').write_text('window.IPL='+json.dumps(result,allow_nan=False)+';\nwindow.QUALITY='+json.dumps(q)+';',encoding='utf8'); (ROOT/'docs/quality.json').write_text(json.dumps(q,indent=2)); print(q)

    reconciliation = {
        'raw': raw_count,
        'duplicates_removed': duplicate_count,
        'excluded_innings_above_2': excluded_innings,
        'cleaned': len(d),
        'matches': int(d.matchId.nunique()),
        'seasons': int(d.year.nunique()),
        'missing_ball': int(d.ball.isna().sum()),
        'runs': int(d.runs.sum()),
        'wickets': int(d.wicket.sum()),
        'legal_balls': int(d.legal.sum()),
        'balls_faced': int(d.faced.sum())
    }

    if raw_count != len(d) + duplicate_count + excluded_innings:
        raise ValueError('Row reconciliation failed')

    (ROOT/'docs/reconciliation.json').write_text(
        json.dumps(reconciliation, indent=2)
    )

    pd.DataFrame([
        {'check': 'Exact duplicates',
         'affected_rows': duplicate_count,
         'action': 'Removed'},
        {'check': 'Additional innings',
         'affected_rows': excluded_innings,
         'action': 'Excluded'},
        {'check': 'Unmatched match IDs',
         'affected_rows': unmatched_count,
         'action': 'Validated'},
        {'check': 'Missing required fields',
         'affected_rows': missing_required,
         'action': 'Validated'}
    ]).to_csv(ROOT/'docs/cleaning_log.csv', index=False)

    print(json.dumps(reconciliation, indent=2))

if __name__=='__main__': build()
