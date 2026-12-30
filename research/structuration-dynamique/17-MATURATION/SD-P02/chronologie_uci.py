#!/usr/bin/env python3
"""SD-P02: reproducible ideal-storage composition diagnostic on UCI 235.
Original measurements CC BY 4.0, Hebrail and Berard (2006), doi:10.24432/C58K54.
Supply chosen after observing each day; reordering is a counterfactual, not observed operation.
"""
import argparse, csv, datetime as dt, hashlib, io, json, random, statistics as st, zipfile
from collections import defaultdict, Counter
from fractions import Fraction
from pathlib import Path

EXPECTED_SHA256="9f84b46ade8a2d8e1286ec4b2b6c2987a45a755c59f263be3b3b3d10dfbda3ff"
N=1440
START, END=dt.date(2007,1,1),dt.date(2007,3,31)
SEED, REPEATS=302026, 32

def load(path):
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest==EXPECTED_SHA256, digest
    days=defaultdict(dict); missing=Counter()
    with zipfile.ZipFile(path) as z, z.open("household_power_consumption.txt") as handle:
        reader=csv.DictReader(io.TextIOWrapper(handle,encoding="utf-8"), delimiter=";")
        for row in reader:
            day=dt.datetime.strptime(row["Date"],"%d/%m/%Y").date()
            if day<START: continue
            if day>END: break
            clock=dt.time.fromisoformat(row["Time"])
            assert clock.second==0
            minute=clock.hour*60+clock.minute
            assert minute not in days[day]
            vals=[row[f"Sub_metering_{i}"] for i in (1,2,3)]
            if any(v in ("?","") for v in vals):
                days[day][minute]=None; missing[str(day)]+=1
            else:
                exact=[Fraction(v) for v in vals]
                assert all(v.denominator==1 and v>=0 for v in exact)
                days[day][minute]=tuple(int(v) for v in exact)
    return days,missing,digest

def prefixes(values):
    n=len(values); total=sum(values)
    s=0; out=[0]
    for value in values:
        s+=n*value-total; out.append(s)
    assert out[-1]==0
    return out

def span(values):
    p=prefixes(values)
    return max(p)-min(p)

def interval_bruteforce(values):
    # independent direct exact interval-deficit check on reduced 24-hour blocks
    n=len(values); tot=sum(values); m=0
    for a in range(n):
        subtotal=0
        for k in range(1,n+1):
            subtotal+=n*values[(a+k-1)%n]-tot
            m=max(m,subtotal)
    return m

def quantile_summary(xs):
    return dict(min=min(xs), median=st.median(xs), max=max(xs), count=len(xs))

def run(path):
    days,missing,digest=load(path)
    rng=random.Random(SEED); daily=[]; rejected=[]
    for i in range((END-START).days+1):
        day=START+dt.timedelta(days=i); record=days[day]
        if set(record)!=set(range(N)) or any(v is None for v in record.values()):
            rejected.append(dict(date=str(day), present=len(record), missing_measurements=missing[str(day)]));continue
        samples=[record[t] for t in range(N)]
        channels=list(zip(*samples)); total=[sum(row) for row in samples]
        C=[prefixes(v) for v in channels]; cumul=prefixes(total)
        assert all(cumul[t]==sum(c[t] for c in C) for t in range(N+1))
        ranges=[max(c)-min(c) for c in C]
        pooled=max(cumul)-min(cumul); separated=sum(ranges)
        # Exact peak alignment identity and equality iff all extrema have a common time.
        peak_gap=sum(map(max,C))-max(cumul); trough_gap=min(cumul)-sum(map(min,C))
        assert peak_gap>=0 and trough_gap>=0 and separated-pooled==peak_gap+trough_gap
        peaks=set.intersection(*[{k for k,x in enumerate(c) if x==max(c)} for c in C])
        troughs=set.intersection(*[{k for k,x in enumerate(c) if x==min(c)} for c in C])
        assert (pooled==separated)==bool(peaks and troughs)
        # exact capacity from sorted joint rows, realizes the max among all row permutations
        sort_max=span(sorted(total))
        assert sort_max==sum(max(0,N*v-sum(total)) for v in total)
        assert pooled<=sort_max
        # joint permutation preserves full empirical vector distribution, not just covariance.
        ref=Counter(samples); shuffled=[]; blocks=[]
        for _ in range(REPEATS):
            order=list(range(N));rng.shuffle(order)
            perm=[samples[j] for j in order]
            assert Counter(perm)==ref
            shuffled.append(span([sum(v) for v in perm]))
            order=list(range(24));rng.shuffle(order)
            perm=[samples[h*60+j] for h in order for j in range(60)]
            assert Counter(perm)==ref
            blocks.append(span([sum(v) for v in perm]))
        hour=[sum(total[i:i+60]) for i in range(0,N,60)]
        assert span(hour)==interval_bruteforce(hour)
        # capacity observed at hour boundaries cannot exceed minute-resolution capacity.
        assert span(hour)*60<=pooled
        den=N*1000  # exact integer values are N*Wh; capacity in kWh
        daily.append(dict(date=str(day),samples=N,energies_kWh=[sum(c)/1000 for c in channels],
            mean_supply_kW=sum(total)/N*60/1000, measured_pooled_kWh=pooled/den,
            separated_kWh=separated/den, saving_fraction=(separated-pooled)/separated if separated else None,
            peak_gap_kWh=peak_gap/den,trough_gap_kWh=trough_gap/den,
            all_common_max=bool(peaks),all_common_min=bool(troughs),
            joint_minute_shuffle_kWh=[x/den for x in shuffled],
            joint_hour_shuffle_kWh=[x/den for x in blocks],
            sorted_joint_max_kWh=sort_max/den,coarse_hour_capacity_kWh=span(hour)/24000,
            chronological_over_minute_median=pooled/st.median(shuffled) if st.median(shuffled) else None,
            chronological_over_hour_median=pooled/st.median(blocks) if st.median(blocks) else None,
            zero_lag_covariance_Wh2=[[sum(x*y for x,y in zip(a,c))/N-sum(a)*sum(c)/N**2 for c in channels] for a in channels]))
    assert len(daily)+len(rejected)==90
    summary=dict(days=len(daily), rejected=rejected, points=N*len(daily),
      shuffle_count_each=len(daily)*REPEATS,
      pooling_saving_fraction=quantile_summary([x["saving_fraction"] for x in daily if x["saving_fraction"] is not None]),
      observed_kWh=quantile_summary([x["measured_pooled_kWh"] for x in daily]),
      separated_kWh=quantile_summary([x["separated_kWh"] for x in daily]),
      observed_over_joint_minute_shuffle_median=quantile_summary([x["chronological_over_minute_median"] for x in daily if x["chronological_over_minute_median"] is not None]),
      observed_over_joint_hour_shuffle_median=quantile_summary([x["chronological_over_hour_median"] for x in daily if x["chronological_over_hour_median"] is not None]),
      observed_gt_minute_median=sum(x["chronological_over_minute_median"]>1 for x in daily),
      observed_gt_hour_median=sum(x["chronological_over_hour_median"]>1 for x in daily),
      strict_pooling_days=sum(x["saving_fraction"]>0 for x in daily),
      observed_lt_hour_median=sum(x["chronological_over_hour_median"]<1 for x in daily))
    return dict(source_doi="10.24432/C58K54", source_sha256=digest, start=str(START),end=str(END),
      seed=SEED,repeats=REPEATS,summary=summary,daily=daily)

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("zip",type=Path); args=parser.parse_args()
    print(json.dumps(run(args.zip),indent=2,allow_nan=False))
