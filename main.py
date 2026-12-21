import os,re
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(i)if x.endswith('.in')][0]
os.makedirs(o,exist_ok=True)
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(rb'took=(\d+)ms',open(i+'/'+f,'rb').read())))))
