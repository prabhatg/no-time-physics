from pathlib import Path
s=Path('original.cpp').read_text()
def edit(start,end,replacement):
    global s
    i=s.index(start)
    j=s.index(end,i)
    s=s[:i]+replacement+s[j:]
edit(' R z=x*x;', '\n}', ' return g*x*x;')
edit(' if(p==-1)return 0;', '\n}', ' return g*(x+y);')
edit(' run(-1,200,1,1,0,0);','  run(p,200,1,0,0,0);',' for(int p:{2}){\n')
Path('power.cpp').write_text(s)
