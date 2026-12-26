"""Reproduce figures from the saved Assignment 2 notebook's reported results."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
OUT=Path(__file__).resolve().parent/'figures'
OUT.mkdir(exist_ok=True)
models=['Decision Tree','Random Forest']
# Values from the notebook: held-out test accuracy, macro precision, recall, F1.
scores=np.array([[433/440, .9846, 433/440, .9841], [438/440, .9957, 438/440, .9955]])*100
colors=['#738598','#2D7458']
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white'})
fig,ax=plt.subplots(figsize=(10,4.8))
x=np.arange(4)
for i in range(2):
 bars=ax.bar(x+(i-.5)*.34,scores[i],.34,label=models[i],color=colors[i])
 ax.bar_label(bars,fmt='%.2f%%',padding=4,fontsize=10)
ax.set_xticks(x,['Accuracy','Macro precision','Macro recall','Macro F1'])
ax.set_ylim(0,113)
ax.set_yticks(np.arange(0,101,20))
ax.set_ylabel('Score (%)')
ax.set_title('Test performance by classifier (n = 440)',loc='left',weight='bold')
ax.legend(loc='upper center',bbox_to_anchor=(.5,-.14),ncol=2,frameon=False)
ax.grid(axis='y',alpha=.16);ax.set_axisbelow(True)
fig.tight_layout();fig.savefig(OUT/'model_performance.png',dpi=180,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4.5))
bars=ax.barh(models,[7,2],color=colors,height=.48)
ax.bar_label(bars,padding=7,fontsize=13,weight='bold')
ax.set_xlim(0,8.5);ax.set_xticks(range(0,9,2));ax.invert_yaxis()
ax.set_xlabel('Incorrect predictions (out of 440)')
ax.set_title('Random Forest made five fewer mistakes',loc='left',weight='bold')
ax.grid(axis='x',alpha=.16);ax.set_axisbelow(True)
fig.tight_layout();fig.savefig(OUT/'test_errors.png',dpi=180,bbox_inches='tight');plt.close(fig)
