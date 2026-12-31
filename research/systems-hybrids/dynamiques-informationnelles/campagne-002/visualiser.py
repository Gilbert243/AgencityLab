"""Rejeu des observations enregistrées, sans recalcul physique."""
import argparse,json, pathlib, numpy as np,pandas as pd
from PIL import Image,ImageDraw,ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from moteur import NAMES,COLORS
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',default='resultats');p.add_argument('--seed',type=int,default=901);a=p.parse_args()
    out=pathlib.Path(a.out);folder=out/f'graine_{a.seed}';city=json.loads((out/'ville.json').read_text())
    data={n:pd.read_csv(folder/f'{n}.csv') for n in NAMES};tr=np.load(folder/'trafic.npz');traffic=tr['position_m'];times=tr['t_s']
    nodes={tuple(n['node']):n for n in city['nodes']};edges=city['edges']
    def xy(n):q=nodes[tuple(n)];return q['x_m'],q['y_m']
    fig,ax=plt.subplots(figsize=(10,9));ax.set_facecolor('#e8eadd')
    lines=[[xy(e['a']),xy(e['b'])] for e in edges];ax.add_collection(LineCollection(lines,colors=['#b58a5e' if e['drag_N_s_m']>2 else '#b9c4c7' for e in edges],linewidths=2.2))
    for n,col in zip(NAMES,COLORS):
        d=data[n];ax.plot(d.x_m,d.y_m,color=col,lw=1.5,label=n,alpha=.8)
    ax.set(xlim=(-8,368),ylim=(-8,368),xlabel='x (m)',ylabel='y (m)',title='Campagne 002 — trajectoires sur une heure');ax.set_aspect('equal');ax.legend(ncol=3);fig.tight_layout();fig.savefig(out/'trajectoires.png',dpi=140);plt.close(fig)
    fig,ax=plt.subplots(4,2,figsize=(15,12),sharex=True)
    for a,(k,label) in zip(ax.flat,[('distance_m','Distance cumulée (m)'),('battery_J','Énergie disponible (J)'),('velocity_m_s','Vitesse signée (m/s)'),('z_m','Altitude (m)'),('power_electric_W','Puissance électrique (W)'),('temperature_K','Température (K)'),('contacts','Épisodes de contact'),('completed_destinations','Destinations atteintes')]):
        for n,c in zip(NAMES,COLORS):a.plot(data[n].t_s/60,data[n][k],color=c,label=n,lw=.7)
        a.set_ylabel(label);a.grid(alpha=.2)
    ax[-1,0].set_xlabel('Temps physique (min)');ax[-1,1].set_xlabel('Temps physique (min)');ax[0,0].legend(ncol=3,fontsize=8);fig.tight_layout();fig.savefig(out/'grandeurs.png',dpi=140);plt.close(fig)
    size=(900,770);font=ImageFont.load_default(size=14);small=ImageFont.load_default(size=12);bold=ImageFont.load_default(size=20)
    def make_map(bounds,detail=False):
        x0,y0,x1,y1=bounds;scale=min(680/(x1-x0),680/(y1-y0))
        def pix(x,y):return (int(25+(x-x0)*scale),int(725-(y-y0)*scale))
        im=Image.new('RGB',size,'#132330');d=ImageDraw.Draw(im)
        d.rectangle((15,35,715,735),fill='#d8dfcf')
        # blocks are rendered separately from physical road network
        for i in range(20):
            for j in range(20):
                x,y=i*18,j*18
                if x+18<x0 or x>x1 or y+18<y0 or y>y1:continue
                a,b=pix(x+3,y+15),pix(x+15,y+3)
                if min(a[0],b[0])<15 or max(a[0],b[0])>715 or min(a[1],b[1])<35 or max(a[1],b[1])>735:continue
                d.rounded_rectangle((*a,*b),radius=2,fill='#84969a',outline='#6d8188')
        for e in edges:
            a,b=pix(*xy(e['a'])),pix(*xy(e['b']))
            if not all(15<=x<=715 and 35<=y<=735 for x,y in (a,b)):continue
            d.line([a,b],fill='#8c7867' if e['drag_N_s_m']>2 else '#465663',width=max(2,int(scale*2.5)))
            d.line([a,b],fill='#c9cecd',width=1)
        for n in nodes.values():
            if not n['signal']:continue
            x,y=pix(n['x_m'],n['y_m'])
            if 18<x<712 and 38<y<732:d.rectangle((x-1,y-1,x+2,y+2),fill='#e3aa26')
        return im,pix
    def gif(name,indices,detail=False,focus='Short'):
        frames=[]
        base,pix=make_map((-5,-5,365,365))
        for idx in indices:
            if detail:
                xx,yy=data[focus].iloc[idx][['x_m','y_m']]
                im,pix=make_map((xx-45,yy-45,xx+45,yy+45),True)
            else:im=base.copy()
            d=ImageDraw.Draw(im);d.text((20,8),'CAMPAGNE 002 / OBSERVATIONS ENREGISTREES',fill='white',font=bold)
            for xx,yy in traffic[idx]:
                x,y=pix(xx,yy)
                if 18<x<712 and 38<y<732:d.rectangle((x-2,y-2,x+2,y+2),fill='#fbf4ce',outline='#263644')
            for i,(n,c) in enumerate(zip(NAMES,COLORS)):
                row=data[n].iloc[idx];x,y=pix(row.x_m,row.y_m)
                if 18<x<712 and 38<y<732:
                    rr=7 if n!='Long' else 9
                    if n=='Long':d.ellipse((x-rr,y-rr,x+rr,y+rr),outline=c,width=2)
                    else:d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=c,outline='white',width=1)
                yy=100+i*84;d.text((738,yy),n,fill=c,font=font)
                d.text((738,yy+19),f"{row.distance_m:,.0f} m | {row.contacts} contacts",fill='#d8e1e4',font=small)
                d.text((738,yy+36),f"{row.velocity_m_s:.2f} m/s | {row.battery_J/1000:.1f} kJ",fill='#d8e1e4',font=small)
            d.text((738,40),f"t = {times[idx]/60:05.2f} min",fill='white',font=font);d.text((738,63),'Zoom local' if detail else 'Ville 360 x 360 m',fill='#c2cbd0',font=small)
            d.text((738,630),'Points clairs = trafic',fill='#d8e1e4',font=small);d.text((738,649),'Copies independantes',fill='#d8e1e4',font=small);d.text((738,668),'Long = temoin Short',fill='#d8e1e4',font=small)
            frames.append(im.convert('P',palette=Image.Palette.ADAPTIVE,colors=96))
        frames[0].save(out/name,save_all=True,append_images=frames[1:],duration=100 if not detail else 170,loop=0,optimize=True)
    gif('rejeu_ville.gif',np.unique(np.linspace(0,len(times)-1,240,dtype=int)))
    # A recorded contact when available; otherwise closest approach.
    focus=max(NAMES,key=lambda n:data[n].contacts.iloc[-1]);df=data[focus]
    changes=np.flatnonzero(np.diff(df.contacts.to_numpy())>0)
    idx=int(changes[0]+1) if len(changes) else int(df.nearest_traffic_m.idxmin())
    gif('rejeu_detail.gif',range(max(0,idx-55),min(len(times),idx+65)),True,focus)
    print('GIF detail',focus,times[idx],flush=True)
if __name__=='__main__':main()
