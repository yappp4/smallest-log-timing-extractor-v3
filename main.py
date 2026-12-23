import os,re
f,=os.listdir(d:=os.getenv('MAKEFUN_INPUT_DIR','/input'))
open(f'{d}/../output/{f[:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(d+'/'+f).read())))))