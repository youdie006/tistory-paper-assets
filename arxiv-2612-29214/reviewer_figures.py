"""Reviewer reconstructions for arXiv 2612.29214. Original manuscript Table 9 and Section 4 equations, no invented measurements."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib import rcParams
import numpy as np
P=Path(__file__).resolve().parent
rcParams.update({'font.family':'DejaVu Sans','font.size':16,'axes.spines.top':False,'axes.spines.right':False})
B='#0072B2'; O='#E69F00'; G='#009E73';D='#304258';BG='#F8FAFC'
def finish(fig,name):
 fig.savefig(P/name,dpi=260,facecolor='white',bbox_inches='tight',pad_inches=.15)
 plt.close(fig)
def foot(ax,text):ax.text(.5,.015,text,transform=ax.transAxes,ha='center',va='bottom',fontsize=11,color='#485569')
# Source appendix Table 9, last column only: group rank Top-30, not source main-text Figure 2.
labels=['ACP740','ToxinPred 3.0','CPP924','AMP Scanner V2'];values=[.62,.61,.81,.84]
fig,ax=plt.subplots(figsize=(11,5));bars=ax.bar(labels,values,color=[B,O,G,D],width=.56)
for bar,val in zip(bars,values):ax.text(bar.get_x()+bar.get_width()/2,val+.018,f'{val:.2f}',ha='center',fontsize=20)
ax.set_ylabel('LLM rule-label accuracy');ax.set_ylim(0,1.05);ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
ax.text(.02,.91,'Top 30 rules ranked by |Lasso coefficient|',transform=ax.transAxes,fontsize=14,color=D)
fig.text(.5,.01,'Reviewer visualization of appendix Table 9 (not the paper\'s Figure 2).',ha='center',fontsize=12,color='#485569');fig.tight_layout(rect=(0,.03,1,1));finish(fig,'reviewer-figure-2-table9-top30.png')

def card(ax,x,y,w,h,head,detail,color):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.02,rounding_size=.035',facecolor=color,edgecolor='#1f364d',lw=1.6))
 ax.text(x+w/2,y+h*.62,head,ha='center',va='center',fontsize=14,fontweight='bold',color='white')
 ax.text(x+w/2,y+h*.29,detail,ha='center',va='center',fontsize=12,color='white')
def arrow(ax,xy,xy2):ax.add_patch(FancyArrowPatch(xy,xy2,arrowstyle='-|>',mutation_scale=24,lw=2.3,color=D,connectionstyle='arc3'))
fig,ax=plt.subplots(figsize=(11,5.6));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
boxes=[(.03,.60,'Token positions','sequence w'),(.36,.60,'Teacher states','layer l / position i'),(.69,.60,'Temporal tree','vector regression'),(.69,.15,'Leaf path formulas','Boolean expressions'),(.36,.15,'Temporal expansion','X, U (+ past operators)'),(.03,.15,'Next layer tree','new rule features')]
for k,(x,y,h,d) in enumerate(boxes):card(ax,x,y,.27,.24,h,d,[B,D,G,G,O,B][k])
for i in (0,1):arrow(ax,(boxes[i][0]+.28,.72),(boxes[i+1][0]-.015,.72))
arrow(ax,(.825,.595),(.825,.42))
for i in (3,4):arrow(ax,(boxes[i][0]-.015,.27),(boxes[i+1][0]+.29,.27))
foot(ax,'Reviewer schematic from the ITDT layerwise construction; no empirical values.');finish(fig,'reviewer-figure-4-itdt-flow.png')
# Finite-string semantics of q OR Xr on ppqrr, confirmed by source original Figure 1.
fig,ax=plt.subplots(figsize=(10.5,5));ax.set(xlim=(-.5,4.7),ylim=(-.4,3.5));ax.axis('off')
rows=[('symbol',['p','p','q','r','r']),('q',['0','0','1','0','0']),('Xr',['0','0','1','1','0']),('q OR Xr',['0','0','1','1','0'])]
for yi,(lab,cells) in enumerate(rows):
 y=3-yi;ax.text(-.5,y,lab,ha='right',va='center',fontsize=16,color=D)
 for j,cell in enumerate(cells):
  color=G if yi==3 and cell=='1' else ('#E9F0F6' if yi>0 else '#D9EAF7')
  ax.add_patch(FancyBboxPatch((j-.32,y-.32),.64,.64,boxstyle='round,pad=.01',facecolor=color,edgecolor=D,lw=1))
  ax.text(j,y,cell,ha='center',va='center',fontsize=18,color='white' if yi==3 and cell=='1' else D)
 for j in range(5):pass
ax.text(2,-.25,'True at zero-based positions 2 and 3; Xr is false at the last position.',ha='center',fontsize=14,color=D)
fig.tight_layout();finish(fig,'reviewer-figure-5-finite-string-next.png')
fig,ax=plt.subplots(figsize=(10.7,4.7));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
card(ax,.035,.48,.25,.3,'Sequence','p  p  q  r  r',B)
card(ax,.375,.48,.25,.3,'Position rule','q at index 2',G)
card(ax,.715,.48,.25,.3,'Count(q)','one match',O)
arrow(ax,(.305,.63),(.355,.63));arrow(ax,(.645,.63),(.695,.63))
ax.text(.5,.29,'The scalar Count(q) is a sequence-level feature. It can be shared across token positions.',ha='center',fontsize=14,color=D)
ax.text(.5,.19,'Count extends pure LTL in the protein experiments; it is not a new wet-lab measurement.',ha='center',fontsize=12,color=D)
foot(ax,'Reviewer reconstruction from the paper\'s Count feature definition.');finish(fig,'reviewer-figure-6-count-feature.png')
data=np.array([[.62,.74,.50,.62],[.76,.60,.47,.61],[.73,.87,.83,.81],[.93,.87,.72,.84]])
fig,ax=plt.subplots(figsize=(10.8,5.2));im=ax.imshow(data,cmap='Blues',vmin=0,vmax=1,aspect='auto')
ax.set_xticks(range(4),['Ranks 1–10','11–20','21–30','Top 30']);ax.set_yticks(range(4),labels)
for i in range(4):
 for j in range(4):ax.text(j,i,f'{data[i,j]:.2f}',ha='center',va='center',color='white' if data[i,j]>.55 else D,fontsize=18)
ax.set_ylabel('Protein classification task');fig.colorbar(im,ax=ax,label='LLM rule-label accuracy',shrink=.82)
fig.text(.5,.01,'Reviewer visualization of appendix Table 9; ranking by |Lasso coefficient|.',ha='center',fontsize=12,color=D)
fig.tight_layout(rect=(0,.035,1,1));finish(fig,'reviewer-figure-7-table9-rank-heatmap.png')
print('created',[(p.name, p.stat().st_size) for p in sorted(P.glob('reviewer-figure-*.png'))])
